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
import type { QuestionProgressEntry, UserProfile } from "../types";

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
}

const AuthContext = createContext<AuthContextValue | null>(null);
const LOCAL_CHECKLIST_KEY = "preparolimpia_checklist_v1";
const LOCAL_PROGRESS_KEY = "preparolimpia_question_progress_v1";
const LEGACY_TOKEN_KEY = "preparolimpia_token";
const MAX_LOCAL_PROGRESS = 500;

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

export function AuthProvider({ children }: { children: ReactNode }) {
  const [user, setUser] = useState<UserProfile | null>(null);
  const [loading, setLoading] = useState<boolean>(true);
  const [checkedKeys, setCheckedKeys] = useState<string[]>(loadLocalChecklist);
  const [questionProgress, setQuestionProgress] =
    useState<QuestionProgressEntry[]>(loadLocalProgress);
  const [progressSyncStatus, setProgressSyncStatus] = useState<
    "idle" | "saving" | "saved" | "error"
  >("idle");
  const progressRef = useRef<QuestionProgressEntry[]>(questionProgress);

  useEffect(() => {
    progressRef.current = questionProgress;
  }, [questionProgress]);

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
        setUser(res.user);
        setCheckedKeys(res.user.completedChecklistKeys || []);
        progressRef.current = remoteProgress;
        setQuestionProgress(remoteProgress);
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
      setUser(res.user);
      setCheckedKeys(res.user.completedChecklistKeys || []);
      progressRef.current = remoteProgress;
      setQuestionProgress(remoteProgress);
      setProgressSyncStatus("idle");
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
      setUser(res.user);
      setCheckedKeys(res.user.completedChecklistKeys || []);
      progressRef.current = remoteProgress;
      setQuestionProgress(remoteProgress);
      setProgressSyncStatus("idle");
    },
    []
  );

  const refreshUser = useCallback(async () => {
    const res = await api.me();
    const remoteProgress = Array.isArray(res.user.questionProgress)
      ? res.user.questionProgress
      : [];
    setUser(res.user);
    setCheckedKeys(res.user.completedChecklistKeys || []);
    progressRef.current = remoteProgress;
    setQuestionProgress(remoteProgress);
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
      } catch {
        // ignore storage errors
      }
      setUser(null);
      setCheckedKeys([]);
      progressRef.current = [];
      setQuestionProgress([]);
      setProgressSyncStatus("idle");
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
