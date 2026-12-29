import {
  createContext,
  useCallback,
  useContext,
  useEffect,
  useRef,
  useState,
  type ReactNode,
} from "react";
import { api } from "../lib/api";
import {
  DEFAULT_STUDY_GOALS,
  STUDY_TIMEZONE,
  getStudyDateKey,
  loadLocalSimuladoHistory,
  mergeSimuladoHistory,
  saveLocalSimuladoHistory,
} from "../lib/studyMetrics";
import type {
  QuestionProgressEntry,
  SimuladoAttemptItem,
  StudyGoals,
  TrackProgressEntry,
  UserProfile,
  VideoProgressEntry,
} from "../types";

interface AuthContextValue {
  user: UserProfile | null;
  loading: boolean;
  login: (email: string, password: string, turnstileToken?: string) => Promise<void>;
  register: (
    name: string,
    email: string,
    password: string,
    turnstileToken?: string,
    nickname?: string
  ) => Promise<void>;
  logout: () => Promise<void>;
  refreshUser: () => Promise<void>;
  updateProfile: (payload: { name?: string; nickname?: string }) => Promise<UserProfile>;
  deleteAccount: (password: string, confirmation: string) => Promise<string>;
  checkedKeys: string[];
  toggleChecklistKey: (key: string) => void;
  isKeyChecked: (key: string) => boolean;
  questionProgress: QuestionProgressEntry[];
  progressSyncStatus: "idle" | "saving" | "saved" | "error";
  recordQuestionProgress: (
    entry: Omit<QuestionProgressEntry, "answeredAt">
  ) => void;
  getQuestionProgress: (questionId: string) => QuestionProgressEntry | undefined;
  clearQuestionProgress: () => void;
  videoProgress: VideoProgressEntry[];
  videoSyncStatus: "idle" | "saving" | "saved" | "error";
  toggleVideoWatched: (videoId: string) => void;
  toggleVideoSaved: (videoId: string) => void;
  getVideoProgress: (videoId: string) => VideoProgressEntry | undefined;
  trackProgress: TrackProgressEntry[];
  studyGoals: StudyGoals;
  studyActivityDates: string[];
  trackSyncStatus: "idle" | "saving" | "saved" | "error";
  startTrack: (trackId: string) => void;
  togglePauseTrack: (trackId: string) => void;
  toggleTrackStep: (trackId: string, stepId: string, totalStepIds: string[]) => void;
  getTrackProgress: (trackId: string) => TrackProgressEntry | undefined;
  updateStudyGoals: (goals: Pick<StudyGoals, "weeklyQuestionsTarget" | "weeklyVideosTarget" | "weeklyModulesTarget">) => void;
  simuladoHistory: SimuladoAttemptItem[];
  simuladoHistoryLoading: boolean;
  refreshSimuladoHistory: () => Promise<void>;
  addSimuladoAttempt: (
    attempt: SimuladoAttemptItem,
    options?: { localOnly?: boolean }
  ) => void;
  removeSimuladoAttempt: (attemptId: string) => void;
}

const AuthContext = createContext<AuthContextValue | null>(null);
const LOCAL_CHECKLIST_KEY = "preparolimpia_checklist_v1";
const LOCAL_PROGRESS_KEY = "preparolimpia_question_progress_v1";
const LOCAL_VIDEO_PROGRESS_KEY = "preparolimpia_video_progress_v1";
const LOCAL_TRACK_PROGRESS_KEY = "preparolimpia_tracks_v1";
const LOCAL_STUDY_GOALS_KEY = "preparolimpia_goals_v1";
const LOCAL_STUDY_DATES_KEY = "preparolimpia_activity_dates_v1";
const LOCAL_SIMULADO_HISTORY_KEY = "preparolimpia_simulado_history_v1";
const LEGACY_TOKEN_KEY = "preparolimpia_token";
const MAX_LOCAL_PROGRESS = 500;
const MAX_LOCAL_VIDEOS = 500;
const MAX_LOCAL_TRACKS = 30;
const MAX_LOCAL_STUDY_DATES = 400;

function loadLocalChecklist(): string[] {
  try {
    const raw = localStorage.getItem(LOCAL_CHECKLIST_KEY);
    const parsed = raw ? JSON.parse(raw) : [];
    return Array.isArray(parsed)
      ? parsed.filter((item): item is string => typeof item === "string")
      : [];
  } catch {
    return [];
  }
}

function saveLocalChecklist(keys: string[]): void {
  try {
    localStorage.setItem(LOCAL_CHECKLIST_KEY, JSON.stringify(keys));
  } catch {
    // ignore storage errors
  }
}

function hasStoredLocalStudyGoals(): boolean {
  try {
    return Boolean(localStorage.getItem(LOCAL_STUDY_GOALS_KEY));
  } catch {
    return false;
  }
}

function isSameStudyGoals(a: StudyGoals, b: StudyGoals): boolean {
  return (
    a.weeklyQuestionsTarget === b.weeklyQuestionsTarget &&
    a.weeklyVideosTarget === b.weeklyVideosTarget &&
    a.weeklyModulesTarget === b.weeklyModulesTarget
  );
}

function parseIsoMs(value?: string | null): number {
  if (!value) return 0;
  const parsed = Date.parse(value);
  return Number.isNaN(parsed) ? 0 : parsed;
}

function mergeChecklists(remote: string[], local: string[]): {
  merged: string[];
  changed: boolean;
} {
  const remoteSet = new Set(remote);
  const merged = Array.from(new Set([...remote, ...local])).slice(0, 200);
  const changed = merged.some((key) => !remoteSet.has(key));
  return { merged, changed };
}

function mergeQuestionProgressLists(
  remote: QuestionProgressEntry[],
  local: QuestionProgressEntry[]
): { merged: QuestionProgressEntry[]; changed: boolean } {
  const byId = new Map<string, QuestionProgressEntry>();
  for (const item of remote) {
    byId.set(item.questionId, item);
  }
  let changed = false;
  for (const item of local) {
    const existing = byId.get(item.questionId);
    if (!existing) {
      byId.set(item.questionId, item);
      changed = true;
    } else if (parseIsoMs(item.answeredAt) > parseIsoMs(existing.answeredAt)) {
      byId.set(item.questionId, item);
      changed = true;
    }
  }
  return {
    merged: Array.from(byId.values()).slice(-MAX_LOCAL_PROGRESS),
    changed,
  };
}

function mergeVideoProgressLists(
  remote: VideoProgressEntry[],
  local: VideoProgressEntry[]
): { merged: VideoProgressEntry[]; changed: boolean } {
  const byId = new Map<string, VideoProgressEntry>();
  for (const item of remote) {
    if (item.watched || item.saved) {
      byId.set(item.videoId, item);
    }
  }
  let changed = false;
  for (const item of local) {
    if (!item.watched && !item.saved) continue;
    const existing = byId.get(item.videoId);
    if (!existing) {
      byId.set(item.videoId, item);
      changed = true;
    } else {
      const watched = existing.watched || item.watched;
      const saved = existing.saved || item.saved;
      const updatedAt =
        parseIsoMs(item.updatedAt) > parseIsoMs(existing.updatedAt)
          ? item.updatedAt
          : existing.updatedAt;
      if (watched !== existing.watched || saved !== existing.saved) {
        byId.set(item.videoId, {
          videoId: item.videoId,
          watched,
          saved,
          updatedAt,
        });
        changed = true;
      }
    }
  }
  return {
    merged: Array.from(byId.values()).slice(-MAX_LOCAL_VIDEOS),
    changed,
  };
}

function mergeTrackProgressLists(
  remote: TrackProgressEntry[],
  local: TrackProgressEntry[]
): { merged: TrackProgressEntry[]; changed: boolean } {
  const byId = new Map<string, TrackProgressEntry>();
  for (const item of remote) {
    byId.set(item.trackId, item);
  }
  let changed = false;
  for (const item of local) {
    const existing = byId.get(item.trackId);
    if (!existing) {
      byId.set(item.trackId, item);
      changed = true;
      continue;
    }
    const mergedSteps = Array.from(
      new Set([...existing.completedStepIds, ...item.completedStepIds])
    );
    const localNewer = parseIsoMs(item.updatedAt) > parseIsoMs(existing.updatedAt);
    const mergedStatus =
      existing.status === "completed" || item.status === "completed"
        ? "completed"
        : localNewer
          ? item.status
          : existing.status;
    const startedAt =
      parseIsoMs(item.startedAt) > 0 &&
      (parseIsoMs(existing.startedAt) === 0 ||
        parseIsoMs(item.startedAt) < parseIsoMs(existing.startedAt))
        ? item.startedAt
        : existing.startedAt;
    const updatedAt = localNewer ? item.updatedAt : existing.updatedAt;
    const lastActivityAt =
      parseIsoMs(item.lastActivityAt) > parseIsoMs(existing.lastActivityAt)
        ? item.lastActivityAt || null
        : existing.lastActivityAt || null;

    if (
      mergedSteps.length !== existing.completedStepIds.length ||
      mergedStatus !== existing.status ||
      startedAt !== existing.startedAt ||
      updatedAt !== existing.updatedAt ||
      lastActivityAt !== (existing.lastActivityAt || null)
    ) {
      byId.set(item.trackId, {
        trackId: item.trackId,
        status: mergedStatus,
        completedStepIds: mergedSteps,
        startedAt,
        updatedAt,
        lastActivityAt,
      });
      changed = true;
    }
  }
  return {
    merged: Array.from(byId.values()).slice(-MAX_LOCAL_TRACKS),
    changed,
  };
}

function mergeStudyDates(remote: string[], local: string[]): {
  merged: string[];
  changed: boolean;
} {
  const remoteSet = new Set(remote);
  const merged = Array.from(new Set([...remote, ...local]))
    .sort()
    .slice(-MAX_LOCAL_STUDY_DATES);
  const changed = merged.some((d) => !remoteSet.has(d));
  return { merged, changed };
}

interface SyncQueueState<T> {
  version: number;
  inFlight: boolean;
  hasPending: boolean;
  pendingPayload: T | null;
}

function createSyncQueue<T>(): SyncQueueState<T> {
  return {
    version: 0,
    inFlight: false,
    hasPending: false,
    pendingPayload: null,
  };
}

function invalidateQueue<T>(queue: SyncQueueState<T>): void {
  queue.version += 1;
  queue.hasPending = false;
  queue.pendingPayload = null;
}

function isValidProgressEntry(item: unknown): item is QuestionProgressEntry {
  if (!item || typeof item !== "object") return false;
  const candidate = item as Record<string, unknown>;
  return (
    typeof candidate.questionId === "string" &&
    candidate.questionId.length > 0 &&
    typeof candidate.correct === "boolean" &&
    typeof candidate.answeredAt === "string" &&
    (candidate.selectedOption === undefined ||
      typeof candidate.selectedOption === "string") &&
    (candidate.selfAssessed === undefined ||
      typeof candidate.selfAssessed === "boolean")
  );
}

function loadLocalProgress(): QuestionProgressEntry[] {
  try {
    const raw = localStorage.getItem(LOCAL_PROGRESS_KEY);
    const parsed = raw ? JSON.parse(raw) : [];
    if (!Array.isArray(parsed)) return [];
    return parsed.filter(isValidProgressEntry).slice(-MAX_LOCAL_PROGRESS);
  } catch {
    return [];
  }
}

function saveLocalProgress(entries: QuestionProgressEntry[]): void {
  try {
    localStorage.setItem(LOCAL_PROGRESS_KEY, JSON.stringify(entries));
  } catch {
    // ignore storage errors
  }
}

function isValidVideoProgressEntry(item: unknown): item is VideoProgressEntry {
  if (!item || typeof item !== "object") return false;
  const candidate = item as Record<string, unknown>;
  return (
    typeof candidate.videoId === "string" &&
    candidate.videoId.length > 0 &&
    typeof candidate.watched === "boolean" &&
    typeof candidate.saved === "boolean" &&
    typeof candidate.updatedAt === "string"
  );
}

function loadLocalVideoProgress(): VideoProgressEntry[] {
  try {
    const raw = localStorage.getItem(LOCAL_VIDEO_PROGRESS_KEY);
    const parsed = raw ? JSON.parse(raw) : [];
    if (!Array.isArray(parsed)) return [];
    return parsed.filter(isValidVideoProgressEntry).slice(-MAX_LOCAL_VIDEOS);
  } catch {
    return [];
  }
}

function saveLocalVideoProgress(entries: VideoProgressEntry[]): void {
  try {
    localStorage.setItem(LOCAL_VIDEO_PROGRESS_KEY, JSON.stringify(entries));
  } catch {
    // ignore storage errors
  }
}

function isValidTrackProgressEntry(item: unknown): item is TrackProgressEntry {
  if (!item || typeof item !== "object") return false;
  const c = item as Record<string, unknown>;
  return (
    typeof c.trackId === "string" &&
    c.trackId.length > 0 &&
    (c.status === "active" || c.status === "paused" || c.status === "completed") &&
    Array.isArray(c.completedStepIds) &&
    c.completedStepIds.every((id) => typeof id === "string") &&
    typeof c.startedAt === "string" &&
    typeof c.updatedAt === "string"
  );
}

function loadLocalTrackProgress(): TrackProgressEntry[] {
  try {
    const raw = localStorage.getItem(LOCAL_TRACK_PROGRESS_KEY);
    const parsed = raw ? JSON.parse(raw) : [];
    if (!Array.isArray(parsed)) return [];
    return parsed.filter(isValidTrackProgressEntry).slice(-MAX_LOCAL_TRACKS);
  } catch {
    return [];
  }
}

function saveLocalTrackProgress(entries: TrackProgressEntry[]): void {
  try {
    localStorage.setItem(LOCAL_TRACK_PROGRESS_KEY, JSON.stringify(entries));
  } catch {
    // ignore storage errors
  }
}

function loadLocalStudyGoals(): StudyGoals {
  try {
    const raw = localStorage.getItem(LOCAL_STUDY_GOALS_KEY);
    if (!raw) return DEFAULT_STUDY_GOALS;
    const parsed = JSON.parse(raw) as Partial<StudyGoals>;
    const clamp = (val: unknown, fallback: number, min: number, max: number) =>
      typeof val === "number" && Number.isFinite(val)
        ? Math.min(max, Math.max(min, Math.round(val)))
        : fallback;
    return {
      weeklyQuestionsTarget: clamp(
        parsed.weeklyQuestionsTarget,
        DEFAULT_STUDY_GOALS.weeklyQuestionsTarget,
        1,
        200
      ),
      weeklyVideosTarget: clamp(
        parsed.weeklyVideosTarget,
        DEFAULT_STUDY_GOALS.weeklyVideosTarget,
        1,
        50
      ),
      weeklyModulesTarget: clamp(
        parsed.weeklyModulesTarget,
        DEFAULT_STUDY_GOALS.weeklyModulesTarget,
        1,
        20
      ),
      timezone: STUDY_TIMEZONE,
    };
  } catch {
    return DEFAULT_STUDY_GOALS;
  }
}

function saveLocalStudyGoals(goals: StudyGoals): void {
  try {
    localStorage.setItem(LOCAL_STUDY_GOALS_KEY, JSON.stringify(goals));
  } catch {
    // ignore storage errors
  }
}

function loadLocalStudyDates(): string[] {
  try {
    const raw = localStorage.getItem(LOCAL_STUDY_DATES_KEY);
    const parsed = raw ? JSON.parse(raw) : [];
    if (!Array.isArray(parsed)) return [];
    return parsed
      .filter((d): d is string => typeof d === "string" && /^\d{4}-\d{2}-\d{2}$/.test(d))
      .slice(-MAX_LOCAL_STUDY_DATES);
  } catch {
    return [];
  }
}

function saveLocalStudyDates(dates: string[]): void {
  try {
    localStorage.setItem(LOCAL_STUDY_DATES_KEY, JSON.stringify(dates));
  } catch {
    // ignore storage errors
  }
}

export function AuthProvider({ children }: { children: ReactNode }) {
  const [user, setUser] = useState<UserProfile | null>(null);
  const [loading, setLoading] = useState<boolean>(true);
  const [checkedKeys, setCheckedKeys] = useState<string[]>(loadLocalChecklist);
  const [questionProgress, setQuestionProgress] =
    useState<QuestionProgressEntry[]>(loadLocalProgress);
  const [progressSyncStatus, setProgressSyncStatus] = useState<
    "idle" | "saving" | "saved" | "error"
  >("idle");
  const [videoProgress, setVideoProgress] = useState<VideoProgressEntry[]>(
    loadLocalVideoProgress
  );
  const [videoSyncStatus, setVideoSyncStatus] = useState<
    "idle" | "saving" | "saved" | "error"
  >("idle");
  const [trackProgress, setTrackProgress] = useState<TrackProgressEntry[]>(
    loadLocalTrackProgress
  );
  const [studyGoals, setStudyGoals] = useState<StudyGoals>(loadLocalStudyGoals);
  const [studyActivityDates, setStudyActivityDates] = useState<string[]>(
    loadLocalStudyDates
  );
  const [trackSyncStatus, setTrackSyncStatus] = useState<
    "idle" | "saving" | "saved" | "error"
  >("idle");
  const [simuladoHistory, setSimuladoHistory] = useState<SimuladoAttemptItem[]>(
    loadLocalSimuladoHistory
  );
  const [simuladoHistoryLoading, setSimuladoHistoryLoading] = useState<boolean>(false);

  const checkedKeysRef = useRef<string[]>(checkedKeys);
  const progressRef = useRef<QuestionProgressEntry[]>(questionProgress);
  const videoProgressRef = useRef<VideoProgressEntry[]>(videoProgress);
  const trackProgressRef = useRef<TrackProgressEntry[]>(trackProgress);
  const studyGoalsRef = useRef<StudyGoals>(studyGoals);
  const studyDatesRef = useRef<string[]>(studyActivityDates);

  const checklistQueueRef = useRef(createSyncQueue<string[]>());
  const progressQueueRef = useRef(createSyncQueue<QuestionProgressEntry[]>());
  const videoQueueRef = useRef(createSyncQueue<VideoProgressEntry[]>());
  const studyQueueRef = useRef(
    createSyncQueue<{
      tracks: TrackProgressEntry[];
      goals: StudyGoals;
      activityDates: string[];
    }>()
  );

  useEffect(() => {
    checkedKeysRef.current = checkedKeys;
  }, [checkedKeys]);

  useEffect(() => {
    progressRef.current = questionProgress;
  }, [questionProgress]);

  useEffect(() => {
    videoProgressRef.current = videoProgress;
  }, [videoProgress]);

  useEffect(() => {
    trackProgressRef.current = trackProgress;
  }, [trackProgress]);

  useEffect(() => {
    studyGoalsRef.current = studyGoals;
  }, [studyGoals]);

  useEffect(() => {
    studyDatesRef.current = studyActivityDates;
  }, [studyActivityDates]);

  const invalidateAllSyncQueues = useCallback(() => {
    invalidateQueue(checklistQueueRef.current);
    invalidateQueue(progressQueueRef.current);
    invalidateQueue(videoQueueRef.current);
    invalidateQueue(studyQueueRef.current);
  }, []);

  const enqueueChecklistSync = useCallback(
    (keys: string[], options?: { clearLocalOnSuccess?: boolean }) => {
      const queue = checklistQueueRef.current;
      queue.version += 1;
      queue.pendingPayload = keys;
      queue.hasPending = true;

      if (queue.inFlight) return;
      queue.inFlight = true;

      const clearOnSuccess = Boolean(options?.clearLocalOnSuccess);
      void (async () => {
        try {
          while (queue.hasPending) {
            const payload = queue.pendingPayload!;
            const sentVersion = queue.version;
            queue.hasPending = false;
            queue.pendingPayload = null;
            try {
              const res = await api.saveChecklist(payload);
              if (clearOnSuccess) {
                try {
                  localStorage.removeItem(LOCAL_CHECKLIST_KEY);
                } catch {
                  // ignore storage errors
                }
              }
              if (
                sentVersion === queue.version &&
                Array.isArray(res.completedChecklistKeys)
              ) {
                checkedKeysRef.current = res.completedChecklistKeys;
                setCheckedKeys(res.completedChecklistKeys);
              }
            } catch {
              if (sentVersion === queue.version) {
                saveLocalChecklist(payload);
              }
            }
          }
        } finally {
          queue.inFlight = false;
        }
      })();
    },
    []
  );

  const enqueueQuestionProgressSync = useCallback(
    (entries: QuestionProgressEntry[], options?: { clearLocalOnSuccess?: boolean }) => {
      const queue = progressQueueRef.current;
      queue.version += 1;
      queue.pendingPayload = entries;
      queue.hasPending = true;
      setProgressSyncStatus("saving");

      if (queue.inFlight) return;
      queue.inFlight = true;

      const clearOnSuccess = Boolean(options?.clearLocalOnSuccess);
      void (async () => {
        try {
          while (queue.hasPending) {
            const payload = queue.pendingPayload!;
            const sentVersion = queue.version;
            queue.hasPending = false;
            queue.pendingPayload = null;
            try {
              const res = await api.saveQuestionProgress(payload);
              if (clearOnSuccess) {
                try {
                  localStorage.removeItem(LOCAL_PROGRESS_KEY);
                } catch {
                  // ignore storage errors
                }
              }
              if (sentVersion === queue.version) {
                setProgressSyncStatus("saved");
                if (Array.isArray(res.questionProgress)) {
                  progressRef.current = res.questionProgress;
                  setQuestionProgress(res.questionProgress);
                }
              }
            } catch {
              if (sentVersion === queue.version) {
                saveLocalProgress(payload);
                setProgressSyncStatus("error");
              }
            }
          }
        } finally {
          queue.inFlight = false;
        }
      })();
    },
    []
  );

  const enqueueVideoProgressSync = useCallback(
    (entries: VideoProgressEntry[], options?: { clearLocalOnSuccess?: boolean }) => {
      const queue = videoQueueRef.current;
      queue.version += 1;
      queue.pendingPayload = entries;
      queue.hasPending = true;
      setVideoSyncStatus("saving");

      if (queue.inFlight) return;
      queue.inFlight = true;

      const clearOnSuccess = Boolean(options?.clearLocalOnSuccess);
      void (async () => {
        try {
          while (queue.hasPending) {
            const payload = queue.pendingPayload!;
            const sentVersion = queue.version;
            queue.hasPending = false;
            queue.pendingPayload = null;
            try {
              const res = await api.saveVideoProgress(payload);
              if (clearOnSuccess) {
                try {
                  localStorage.removeItem(LOCAL_VIDEO_PROGRESS_KEY);
                } catch {
                  // ignore storage errors
                }
              }
              if (sentVersion === queue.version) {
                setVideoSyncStatus("saved");
                if (Array.isArray(res.videoProgress)) {
                  videoProgressRef.current = res.videoProgress;
                  setVideoProgress(res.videoProgress);
                }
              }
            } catch {
              if (sentVersion === queue.version) {
                saveLocalVideoProgress(payload);
                setVideoSyncStatus("error");
              }
            }
          }
        } finally {
          queue.inFlight = false;
        }
      })();
    },
    []
  );

  const enqueueStudyStateSync = useCallback(
    (
      payloadInput: {
        tracks: TrackProgressEntry[];
        goals: StudyGoals;
        activityDates: string[];
      },
      options?: { clearLocalOnSuccess?: boolean }
    ) => {
      const queue = studyQueueRef.current;
      queue.version += 1;
      queue.pendingPayload = payloadInput;
      queue.hasPending = true;
      setTrackSyncStatus("saving");

      if (queue.inFlight) return;
      queue.inFlight = true;

      const clearOnSuccess = Boolean(options?.clearLocalOnSuccess);
      void (async () => {
        try {
          while (queue.hasPending) {
            const payload = queue.pendingPayload!;
            const sentVersion = queue.version;
            queue.hasPending = false;
            queue.pendingPayload = null;
            try {
              const res = await api.saveStudyTracks(payload);
              if (clearOnSuccess) {
                try {
                  localStorage.removeItem(LOCAL_TRACK_PROGRESS_KEY);
                  localStorage.removeItem(LOCAL_STUDY_GOALS_KEY);
                  localStorage.removeItem(LOCAL_STUDY_DATES_KEY);
                } catch {
                  // ignore storage errors
                }
              }
              if (sentVersion === queue.version) {
                setTrackSyncStatus("saved");
                if (Array.isArray(res.trackProgress)) {
                  trackProgressRef.current = res.trackProgress;
                  setTrackProgress(res.trackProgress);
                }
                if (res.studyGoals) {
                  studyGoalsRef.current = res.studyGoals;
                  setStudyGoals(res.studyGoals);
                }
                if (Array.isArray(res.studyActivityDates)) {
                  studyDatesRef.current = res.studyActivityDates;
                  setStudyActivityDates(res.studyActivityDates);
                }
              }
            } catch {
              if (sentVersion === queue.version) {
                saveLocalTrackProgress(payload.tracks);
                saveLocalStudyGoals(payload.goals);
                saveLocalStudyDates(payload.activityDates);
                setTrackSyncStatus("error");
              }
            }
          }
        } finally {
          queue.inFlight = false;
        }
      })();
    },
    []
  );

  const applyRemoteUserState = useCallback((remoteUser: UserProfile) => {
    const remoteChecklist = Array.isArray(remoteUser.completedChecklistKeys)
      ? remoteUser.completedChecklistKeys
      : [];
    const remoteProgress = Array.isArray(remoteUser.questionProgress)
      ? remoteUser.questionProgress
      : [];
    const remoteVideos = Array.isArray(remoteUser.videoProgress)
      ? remoteUser.videoProgress
      : [];
    const remoteTracks = Array.isArray(remoteUser.trackProgress)
      ? remoteUser.trackProgress
      : [];
    const remoteGoals = remoteUser.studyGoals || DEFAULT_STUDY_GOALS;
    const remoteDates = Array.isArray(remoteUser.studyActivityDates)
      ? remoteUser.studyActivityDates
      : [];

    setUser(remoteUser);
    checkedKeysRef.current = remoteChecklist;
    setCheckedKeys(remoteChecklist);
    progressRef.current = remoteProgress;
    setQuestionProgress(remoteProgress);
    videoProgressRef.current = remoteVideos;
    setVideoProgress(remoteVideos);
    trackProgressRef.current = remoteTracks;
    setTrackProgress(remoteTracks);
    studyGoalsRef.current = remoteGoals;
    setStudyGoals(remoteGoals);
    studyDatesRef.current = remoteDates;
    setStudyActivityDates(remoteDates);
  }, []);

  const mergeGuestStateIntoRemoteUser = useCallback(
    (remoteUser: UserProfile) => {
      invalidateAllSyncQueues();

      const remoteChecklist = Array.isArray(remoteUser.completedChecklistKeys)
        ? remoteUser.completedChecklistKeys
        : [];
      const remoteProgress = Array.isArray(remoteUser.questionProgress)
        ? remoteUser.questionProgress
        : [];
      const remoteVideos = Array.isArray(remoteUser.videoProgress)
        ? remoteUser.videoProgress
        : [];
      const remoteTracks = Array.isArray(remoteUser.trackProgress)
        ? remoteUser.trackProgress
        : [];
      const remoteGoals = remoteUser.studyGoals || DEFAULT_STUDY_GOALS;
      const remoteDates = Array.isArray(remoteUser.studyActivityDates)
        ? remoteUser.studyActivityDates
        : [];

      const localChecklist = loadLocalChecklist();
      const localProgress = loadLocalProgress();
      const localVideos = loadLocalVideoProgress();
      const localTracks = loadLocalTrackProgress();
      const localDates = loadLocalStudyDates();
      const localGoals = loadLocalStudyGoals();
      const hasCustomLocalGoals =
        hasStoredLocalStudyGoals() && !isSameStudyGoals(localGoals, DEFAULT_STUDY_GOALS);

      const checklistMerge = mergeChecklists(remoteChecklist, localChecklist);
      const progressMerge = mergeQuestionProgressLists(remoteProgress, localProgress);
      const videoMerge = mergeVideoProgressLists(remoteVideos, localVideos);
      const trackMerge = mergeTrackProgressLists(remoteTracks, localTracks);
      const datesMerge = mergeStudyDates(remoteDates, localDates);

      const shouldAdoptLocalGoals =
        hasCustomLocalGoals && isSameStudyGoals(remoteGoals, DEFAULT_STUDY_GOALS);
      const mergedGoals = shouldAdoptLocalGoals ? localGoals : remoteGoals;

      setUser(remoteUser);
      checkedKeysRef.current = checklistMerge.merged;
      setCheckedKeys(checklistMerge.merged);
      progressRef.current = progressMerge.merged;
      setQuestionProgress(progressMerge.merged);
      videoProgressRef.current = videoMerge.merged;
      setVideoProgress(videoMerge.merged);
      trackProgressRef.current = trackMerge.merged;
      setTrackProgress(trackMerge.merged);
      studyGoalsRef.current = mergedGoals;
      setStudyGoals(mergedGoals);
      studyDatesRef.current = datesMerge.merged;
      setStudyActivityDates(datesMerge.merged);

      setProgressSyncStatus("idle");
      setVideoSyncStatus("idle");
      setTrackSyncStatus("idle");

      if (checklistMerge.changed) {
        enqueueChecklistSync(checklistMerge.merged, { clearLocalOnSuccess: true });
      }
      if (progressMerge.changed) {
        enqueueQuestionProgressSync(progressMerge.merged, { clearLocalOnSuccess: true });
      }
      if (videoMerge.changed) {
        enqueueVideoProgressSync(videoMerge.merged, { clearLocalOnSuccess: true });
      }
      if (trackMerge.changed || datesMerge.changed || shouldAdoptLocalGoals) {
        enqueueStudyStateSync(
          {
            tracks: trackMerge.merged,
            goals: mergedGoals,
            activityDates: datesMerge.merged,
          },
          { clearLocalOnSuccess: true }
        );
      }
    },
    [
      enqueueChecklistSync,
      enqueueQuestionProgressSync,
      enqueueStudyStateSync,
      enqueueVideoProgressSync,
      invalidateAllSyncQueues,
    ]
  );

  const refreshSimuladoHistory = useCallback(async () => {
    if (!user) {
      setSimuladoHistory(loadLocalSimuladoHistory());
      return;
    }

    setSimuladoHistoryLoading(true);
    try {
      const res = await api.getSimuladoAttempts();
      setSimuladoHistory(
        mergeSimuladoHistory(res.items || [], loadLocalSimuladoHistory())
      );
    } catch {
      setSimuladoHistory(loadLocalSimuladoHistory());
    } finally {
      setSimuladoHistoryLoading(false);
    }
  }, [user]);

  useEffect(() => {
    let cancelled = false;
    if (!user) {
      setSimuladoHistory(loadLocalSimuladoHistory());
      setSimuladoHistoryLoading(false);
      return;
    }

    setSimuladoHistoryLoading(true);
    api
      .getSimuladoAttempts()
      .then((res) => {
        if (!cancelled) {
          setSimuladoHistory(
            mergeSimuladoHistory(res.items || [], loadLocalSimuladoHistory())
          );
        }
      })
      .catch(() => {
        if (!cancelled) {
          setSimuladoHistory(loadLocalSimuladoHistory());
        }
      })
      .finally(() => {
        if (!cancelled) {
          setSimuladoHistoryLoading(false);
        }
      });

    return () => {
      cancelled = true;
    };
  }, [user?.id]);

  const addSimuladoAttempt = useCallback(
    (attempt: SimuladoAttemptItem, options?: { localOnly?: boolean }) => {
      if (options?.localOnly) {
        const nextLocal = [
          attempt,
          ...loadLocalSimuladoHistory().filter((item) => item._id !== attempt._id),
        ];
        saveLocalSimuladoHistory(nextLocal);
      }
      setSimuladoHistory((prev) =>
        mergeSimuladoHistory([attempt], prev, 50)
      );
    },
    []
  );

  const removeSimuladoAttempt = useCallback((attemptId: string) => {
    const localItems = loadLocalSimuladoHistory();
    if (localItems.some((item) => item._id === attemptId)) {
      saveLocalSimuladoHistory(localItems.filter((item) => item._id !== attemptId));
    }
    setSimuladoHistory((prev) => prev.filter((item) => item._id !== attemptId));
  }, []);

  useEffect(() => {
    // Limpa eventual token legado do localStorage após migração para cookie HttpOnly.
    try {
      localStorage.removeItem(LEGACY_TOKEN_KEY);
    } catch {
      // ignore storage errors
    }

    let cancelled = false;
    api
      .me()
      .then((res) => {
        if (cancelled) return;
        applyRemoteUserState(res.user);
      })
      .catch(() => {
        if (!cancelled) {
          setUser(null);
        }
      })
      .finally(() => {
        if (!cancelled) {
          setLoading(false);
        }
      });

    return () => {
      cancelled = true;
    };
  }, [applyRemoteUserState]);

  const login = useCallback(
    async (email: string, password: string, turnstileToken?: string) => {
      const res = await api.login({ email, password, turnstileToken });
      mergeGuestStateIntoRemoteUser(res.user);
    },
    [mergeGuestStateIntoRemoteUser]
  );

  const register = useCallback(
    async (
      name: string,
      email: string,
      password: string,
      turnstileToken?: string,
      nickname?: string
    ) => {
      const res = await api.register({
        name,
        email,
        password,
        turnstileToken,
        ...(nickname ? { nickname } : {}),
      });
      mergeGuestStateIntoRemoteUser(res.user);
    },
    [mergeGuestStateIntoRemoteUser]
  );

  const refreshUser = useCallback(async () => {
    const res = await api.me();
    applyRemoteUserState(res.user);
  }, [applyRemoteUserState]);

  const updateProfile = useCallback(
    async (payload: { name?: string; nickname?: string }) => {
      const res = await api.updateProfile(payload);
      setUser(res.user);
      return res.user;
    },
    []
  );

  const deleteAccount = useCallback(
    async (password: string, confirmation: string) => {
      const res = await api.deleteAccount({ password, confirmation });
      invalidateAllSyncQueues();
      try {
        localStorage.removeItem(LOCAL_CHECKLIST_KEY);
        localStorage.removeItem(LOCAL_PROGRESS_KEY);
        localStorage.removeItem(LOCAL_VIDEO_PROGRESS_KEY);
        localStorage.removeItem(LOCAL_TRACK_PROGRESS_KEY);
        localStorage.removeItem(LOCAL_STUDY_GOALS_KEY);
        localStorage.removeItem(LOCAL_STUDY_DATES_KEY);
        localStorage.removeItem(LOCAL_SIMULADO_HISTORY_KEY);
      } catch {
        // ignore storage errors
      }
      setUser(null);
      checkedKeysRef.current = [];
      setCheckedKeys([]);
      progressRef.current = [];
      setQuestionProgress([]);
      setProgressSyncStatus("idle");
      videoProgressRef.current = [];
      setVideoProgress([]);
      setVideoSyncStatus("idle");
      trackProgressRef.current = [];
      setTrackProgress([]);
      studyGoalsRef.current = DEFAULT_STUDY_GOALS;
      setStudyGoals(DEFAULT_STUDY_GOALS);
      studyDatesRef.current = [];
      setStudyActivityDates([]);
      setTrackSyncStatus("idle");
      setSimuladoHistory([]);
      return res.message;
    },
    [invalidateAllSyncQueues]
  );

  const logout = useCallback(async () => {
    try {
      await api.logout();
    } catch {
      // Clear local session state even if network request fails
    } finally {
      invalidateAllSyncQueues();
      setUser(null);
      const localChecklist = loadLocalChecklist();
      checkedKeysRef.current = localChecklist;
      setCheckedKeys(localChecklist);
      const localProgress = loadLocalProgress();
      progressRef.current = localProgress;
      setQuestionProgress(localProgress);
      setProgressSyncStatus("idle");
      const localVideos = loadLocalVideoProgress();
      videoProgressRef.current = localVideos;
      setVideoProgress(localVideos);
      setVideoSyncStatus("idle");
      const localTracks = loadLocalTrackProgress();
      trackProgressRef.current = localTracks;
      setTrackProgress(localTracks);
      const localGoals = loadLocalStudyGoals();
      studyGoalsRef.current = localGoals;
      setStudyGoals(localGoals);
      const localDates = loadLocalStudyDates();
      studyDatesRef.current = localDates;
      setStudyActivityDates(localDates);
      setTrackSyncStatus("idle");
      setSimuladoHistory(loadLocalSimuladoHistory());
    }
  }, [invalidateAllSyncQueues]);

  const toggleChecklistKey = useCallback(
    (key: string) => {
      const prev = checkedKeysRef.current;
      const next = prev.includes(key)
        ? prev.filter((item) => item !== key)
        : [...prev, key];

      checkedKeysRef.current = next;
      setCheckedKeys(next);

      if (!user) {
        saveLocalChecklist(next);
        return;
      }

      enqueueChecklistSync(next);
    },
    [user, enqueueChecklistSync]
  );

  const isKeyChecked = useCallback(
    (key: string) => checkedKeys.includes(key),
    [checkedKeys]
  );

  const persistProgress = useCallback(
    (next: QuestionProgressEntry[]) => {
      progressRef.current = next;
      setQuestionProgress(next);

      if (!user) {
        saveLocalProgress(next);
        setProgressSyncStatus("idle");
        return;
      }

      enqueueQuestionProgressSync(next);
    },
    [user, enqueueQuestionProgressSync]
  );

  const recordQuestionProgress = useCallback(
    (entry: Omit<QuestionProgressEntry, "answeredAt">) => {
      const normalized: QuestionProgressEntry = {
        questionId: entry.questionId,
        ...(entry.selectedOption ? { selectedOption: entry.selectedOption } : {}),
        correct: Boolean(entry.correct),
        selfAssessed: Boolean(entry.selfAssessed),
        answeredAt: new Date().toISOString(),
      };

      const filtered = progressRef.current.filter(
        (item) => item.questionId !== normalized.questionId
      );
      const next = [...filtered, normalized].slice(-MAX_LOCAL_PROGRESS);
      persistProgress(next);
    },
    [persistProgress]
  );

  const getQuestionProgress = useCallback(
    (questionId: string) =>
      questionProgress.find((item) => item.questionId === questionId),
    [questionProgress]
  );

  const clearQuestionProgress = useCallback(() => {
    try {
      localStorage.removeItem(LOCAL_PROGRESS_KEY);
    } catch {
      // ignore storage errors
    }
    persistProgress([]);
  }, [persistProgress]);

  const persistVideoProgress = useCallback(
    (next: VideoProgressEntry[]) => {
      videoProgressRef.current = next;
      setVideoProgress(next);

      if (!user) {
        saveLocalVideoProgress(next);
        setVideoSyncStatus("idle");
        return;
      }

      enqueueVideoProgressSync(next);
    },
    [user, enqueueVideoProgressSync]
  );

  const updateVideoFlag = useCallback(
    (videoId: string, field: "watched" | "saved") => {
      const existing = videoProgressRef.current.find(
        (item) => item.videoId === videoId
      );
      const nextEntry: VideoProgressEntry = {
        videoId,
        watched: field === "watched" ? !existing?.watched : Boolean(existing?.watched),
        saved: field === "saved" ? !existing?.saved : Boolean(existing?.saved),
        updatedAt: new Date().toISOString(),
      };
      const filtered = videoProgressRef.current.filter(
        (item) => item.videoId !== videoId
      );
      const next =
        nextEntry.watched || nextEntry.saved
          ? [...filtered, nextEntry].slice(-MAX_LOCAL_VIDEOS)
          : filtered;
      persistVideoProgress(next);
    },
    [persistVideoProgress]
  );

  const toggleVideoWatched = useCallback(
    (videoId: string) => updateVideoFlag(videoId, "watched"),
    [updateVideoFlag]
  );

  const toggleVideoSaved = useCallback(
    (videoId: string) => updateVideoFlag(videoId, "saved"),
    [updateVideoFlag]
  );

  const getVideoProgress = useCallback(
    (videoId: string) => videoProgress.find((item) => item.videoId === videoId),
    [videoProgress]
  );

  const persistStudyState = useCallback(
    (
      nextTracks: TrackProgressEntry[],
      nextGoals: StudyGoals,
      nextDates: string[]
    ) => {
      trackProgressRef.current = nextTracks;
      setTrackProgress(nextTracks);
      studyGoalsRef.current = nextGoals;
      setStudyGoals(nextGoals);
      studyDatesRef.current = nextDates;
      setStudyActivityDates(nextDates);

      if (!user) {
        saveLocalTrackProgress(nextTracks);
        saveLocalStudyGoals(nextGoals);
        saveLocalStudyDates(nextDates);
        setTrackSyncStatus("idle");
        return;
      }

      enqueueStudyStateSync({
        tracks: nextTracks,
        goals: nextGoals,
        activityDates: nextDates,
      });
    },
    [user, enqueueStudyStateSync]
  );

  const withTodayActivityDate = useCallback((current: string[]): string[] => {
    const todayKey = getStudyDateKey();
    if (current.includes(todayKey)) return current;
    return [...current, todayKey].sort().slice(-MAX_LOCAL_STUDY_DATES);
  }, []);

  const startTrack = useCallback(
    (trackId: string) => {
      const nowIso = new Date().toISOString();
      const existing = trackProgressRef.current.find((t) => t.trackId === trackId);
      const updatedEntry: TrackProgressEntry = existing
        ? {
            ...existing,
            status: existing.status === "completed" ? "completed" : "active",
            updatedAt: nowIso,
          }
        : {
            trackId,
            status: "active",
            completedStepIds: [],
            startedAt: nowIso,
            updatedAt: nowIso,
            lastActivityAt: null,
          };
      const filtered = trackProgressRef.current.filter((t) => t.trackId !== trackId);
      const nextTracks = [...filtered, updatedEntry].slice(-MAX_LOCAL_TRACKS);
      persistStudyState(nextTracks, studyGoalsRef.current, studyDatesRef.current);
    },
    [persistStudyState]
  );

  const togglePauseTrack = useCallback(
    (trackId: string) => {
      const existing = trackProgressRef.current.find((t) => t.trackId === trackId);
      if (!existing || existing.status === "completed") return;
      const updatedEntry: TrackProgressEntry = {
        ...existing,
        status: existing.status === "paused" ? "active" : "paused",
        updatedAt: new Date().toISOString(),
      };
      const filtered = trackProgressRef.current.filter((t) => t.trackId !== trackId);
      const nextTracks = [...filtered, updatedEntry].slice(-MAX_LOCAL_TRACKS);
      persistStudyState(nextTracks, studyGoalsRef.current, studyDatesRef.current);
    },
    [persistStudyState]
  );

  const toggleTrackStep = useCallback(
    (trackId: string, stepId: string, totalStepIds: string[]) => {
      const nowIso = new Date().toISOString();
      const existing = trackProgressRef.current.find((t) => t.trackId === trackId);
      const currentSteps = existing ? existing.completedStepIds : [];
      const isAlreadyDone = currentSteps.includes(stepId);
      const nextSteps = isAlreadyDone
        ? currentSteps.filter((id) => id !== stepId)
        : Array.from(new Set([...currentSteps, stepId]));

      const allSet = new Set(totalStepIds);
      const completedValid = nextSteps.filter((id) => allSet.has(id)).length;
      const isComplete = totalStepIds.length > 0 && completedValid >= totalStepIds.length;

      const updatedEntry: TrackProgressEntry = {
        trackId,
        status: isComplete
          ? "completed"
          : existing?.status === "paused"
            ? "active"
            : "active",
        completedStepIds: nextSteps,
        startedAt: existing?.startedAt || nowIso,
        updatedAt: nowIso,
        lastActivityAt: isAlreadyDone ? existing?.lastActivityAt || null : nowIso,
      };
      const filtered = trackProgressRef.current.filter((t) => t.trackId !== trackId);
      const nextTracks = [...filtered, updatedEntry].slice(-MAX_LOCAL_TRACKS);
      const nextDates = isAlreadyDone
        ? studyDatesRef.current
        : withTodayActivityDate(studyDatesRef.current);
      persistStudyState(nextTracks, studyGoalsRef.current, nextDates);
    },
    [persistStudyState, withTodayActivityDate]
  );

  const getTrackProgress = useCallback(
    (trackId: string) => trackProgress.find((t) => t.trackId === trackId),
    [trackProgress]
  );

  const updateStudyGoals = useCallback(
    (
      goalsInput: Pick<
        StudyGoals,
        "weeklyQuestionsTarget" | "weeklyVideosTarget" | "weeklyModulesTarget"
      >
    ) => {
      const clamp = (v: number, min: number, max: number) =>
        Math.min(max, Math.max(min, Math.round(v)));
      const nextGoals: StudyGoals = {
        weeklyQuestionsTarget: clamp(goalsInput.weeklyQuestionsTarget, 1, 200),
        weeklyVideosTarget: clamp(goalsInput.weeklyVideosTarget, 1, 50),
        weeklyModulesTarget: clamp(goalsInput.weeklyModulesTarget, 1, 20),
        timezone: STUDY_TIMEZONE,
      };
      persistStudyState(trackProgressRef.current, nextGoals, studyDatesRef.current);
    },
    [persistStudyState]
  );

  return (
    <AuthContext.Provider
      value={{
        user,
        loading,
        login,
        register,
        logout,
        refreshUser,
        updateProfile,
        deleteAccount,
        checkedKeys,
        toggleChecklistKey,
        isKeyChecked,
        questionProgress,
        progressSyncStatus,
        recordQuestionProgress,
        getQuestionProgress,
        clearQuestionProgress,
        videoProgress,
        videoSyncStatus,
        toggleVideoWatched,
        toggleVideoSaved,
        getVideoProgress,
        trackProgress,
        studyGoals,
        studyActivityDates,
        trackSyncStatus,
        startTrack,
        togglePauseTrack,
        toggleTrackStep,
        getTrackProgress,
        updateStudyGoals,
        simuladoHistory,
        simuladoHistoryLoading,
        refreshSimuladoHistory,
        addSimuladoAttempt,
        removeSimuladoAttempt,
      }}
    >
      {children}
    </AuthContext.Provider>
  );
}

export function useAuth(): AuthContextValue {
  const ctx = useContext(AuthContext);
  if (!ctx) {
    throw new Error("useAuth deve ser usado dentro de AuthProvider");
  }
  return ctx;
}
