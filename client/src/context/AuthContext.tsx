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
import type {
  QuestionProgressEntry,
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
}

const AuthContext = createContext<AuthContextValue | null>(null);
const LOCAL_CHECKLIST_KEY = "preparolimpia_checklist_v1";
const LOCAL_PROGRESS_KEY = "preparolimpia_question_progress_v1";
const LOCAL_VIDEO_PROGRESS_KEY = "preparolimpia_video_progress_v1";
const LOCAL_SIMULADO_HISTORY_KEY = "preparolimpia_simulado_history_v1";
const LEGACY_TOKEN_KEY = "preparolimpia_token";
const MAX_LOCAL_PROGRESS = 500;
const MAX_LOCAL_VIDEOS = 500;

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
  const progressRef = useRef<QuestionProgressEntry[]>(questionProgress);
  const videoProgressRef = useRef<VideoProgressEntry[]>(videoProgress);

  useEffect(() => {
    progressRef.current = questionProgress;
  }, [questionProgress]);

  useEffect(() => {
    videoProgressRef.current = videoProgress;
  }, [videoProgress]);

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
        const remoteProgress = Array.isArray(res.user.questionProgress)
          ? res.user.questionProgress
          : [];
        const remoteVideos = Array.isArray(res.user.videoProgress)
          ? res.user.videoProgress
          : [];
        setUser(res.user);
        setCheckedKeys(res.user.completedChecklistKeys || []);
        progressRef.current = remoteProgress;
        setQuestionProgress(remoteProgress);
        videoProgressRef.current = remoteVideos;
        setVideoProgress(remoteVideos);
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
      const remoteProgress = Array.isArray(res.user.questionProgress)
        ? res.user.questionProgress
        : [];
      const remoteVideos = Array.isArray(res.user.videoProgress)
        ? res.user.videoProgress
        : [];
      setUser(res.user);
      setCheckedKeys(res.user.completedChecklistKeys || []);
      progressRef.current = remoteProgress;
      setQuestionProgress(remoteProgress);
      setProgressSyncStatus("idle");
      videoProgressRef.current = remoteVideos;
      setVideoProgress(remoteVideos);
      setVideoSyncStatus("idle");
    },
    []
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
      const remoteProgress = Array.isArray(res.user.questionProgress)
        ? res.user.questionProgress
        : [];
      const remoteVideos = Array.isArray(res.user.videoProgress)
        ? res.user.videoProgress
        : [];
      setUser(res.user);
      setCheckedKeys(res.user.completedChecklistKeys || []);
      progressRef.current = remoteProgress;
      setQuestionProgress(remoteProgress);
      setProgressSyncStatus("idle");
      videoProgressRef.current = remoteVideos;
      setVideoProgress(remoteVideos);
      setVideoSyncStatus("idle");
    },
    []
  );

  const refreshUser = useCallback(async () => {
    const res = await api.me();
    const remoteProgress = Array.isArray(res.user.questionProgress)
      ? res.user.questionProgress
      : [];
    const remoteVideos = Array.isArray(res.user.videoProgress)
      ? res.user.videoProgress
      : [];
    setUser(res.user);
    setCheckedKeys(res.user.completedChecklistKeys || []);
    progressRef.current = remoteProgress;
    setQuestionProgress(remoteProgress);
    videoProgressRef.current = remoteVideos;
    setVideoProgress(remoteVideos);
  }, []);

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
