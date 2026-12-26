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
} from "../lib/studyMetrics";
import type {
  QuestionProgressEntry,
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
    return Array.isArray(parsed) ? parsed : [];
  } catch {
    return [];
  }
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
  const progressRef = useRef<QuestionProgressEntry[]>(questionProgress);
  const videoProgressRef = useRef<VideoProgressEntry[]>(videoProgress);
  const trackProgressRef = useRef<TrackProgressEntry[]>(trackProgress);
  const studyGoalsRef = useRef<StudyGoals>(studyGoals);
  const studyDatesRef = useRef<string[]>(studyActivityDates);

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

  const applyRemoteUserState = useCallback((remoteUser: UserProfile) => {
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
    setCheckedKeys(remoteUser.completedChecklistKeys || []);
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
  }, []);

  const login = useCallback(
    async (email: string, password: string, turnstileToken?: string) => {
      const res = await api.login({ email, password, turnstileToken });
      applyRemoteUserState(res.user);
      setProgressSyncStatus("idle");
      setVideoSyncStatus("idle");
      setTrackSyncStatus("idle");
    },
    [applyRemoteUserState]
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
      applyRemoteUserState(res.user);
      setProgressSyncStatus("idle");
      setVideoSyncStatus("idle");
      setTrackSyncStatus("idle");
    },
    [applyRemoteUserState]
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
      return res.message;
    },
    []
  );

  const logout = useCallback(async () => {
    try {
      await api.logout();
    } catch {
      // Clear local session state even if network request fails
    } finally {
      setUser(null);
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
    }
  }, []);

  const toggleChecklistKey = useCallback(
    (key: string) => {
      setCheckedKeys((prev) => {
        const next = prev.includes(key)
          ? prev.filter((item) => item !== key)
          : [...prev, key];

        try {
          localStorage.setItem(LOCAL_CHECKLIST_KEY, JSON.stringify(next));
        } catch {
          // ignore
        }

        if (user) {
          api.saveChecklist(next).catch(() => {
            // keep local state if API is temporarily unavailable
          });
        }

        return next;
      });
    },
    [user]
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

      setProgressSyncStatus("saving");
      api
        .saveQuestionProgress(next)
        .then((res) => {
          setProgressSyncStatus("saved");
          if (Array.isArray(res.questionProgress)) {
            progressRef.current = res.questionProgress;
            setQuestionProgress(res.questionProgress);
          }
        })
        .catch(() => {
          saveLocalProgress(next);
          setProgressSyncStatus("error");
        });
    },
    [user]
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

      setVideoSyncStatus("saving");
      api
        .saveVideoProgress(next)
        .then((res) => {
          setVideoSyncStatus("saved");
          if (Array.isArray(res.videoProgress)) {
            videoProgressRef.current = res.videoProgress;
            setVideoProgress(res.videoProgress);
          }
        })
        .catch(() => {
          saveLocalVideoProgress(next);
          setVideoSyncStatus("error");
        });
    },
    [user]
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

      setTrackSyncStatus("saving");
      api
        .saveStudyTracks({
          tracks: nextTracks,
          goals: nextGoals,
          activityDates: nextDates,
        })
        .then((res) => {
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
        })
        .catch(() => {
          saveLocalTrackProgress(nextTracks);
          saveLocalStudyGoals(nextGoals);
          saveLocalStudyDates(nextDates);
          setTrackSyncStatus("error");
        });
    },
    [user]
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
