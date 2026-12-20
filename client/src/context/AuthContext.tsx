import {
  createContext,
  useCallback,
  useContext,
  useEffect,
  useState,
  type ReactNode,
} from "react";
import { api, getStoredToken, setStoredToken } from "../lib/api";
import type { UserProfile } from "../types";

interface AuthContextValue {
  user: UserProfile | null;
  loading: boolean;
  login: (email: string, password: string) => Promise<void>;
  register: (name: string, email: string, password: string) => Promise<void>;
  logout: () => void;
  toggleChecklistKey: (key: string) => void;
  isKeyChecked: (key: string) => boolean;
}

const AuthContext = createContext<AuthContextValue | null>(null);
const LOCAL_CHECKLIST_KEY = "preparolimpia_checklist_v1";

function loadLocalChecklist(): string[] {
  try {
    const raw = localStorage.getItem(LOCAL_CHECKLIST_KEY);
    const parsed = raw ? JSON.parse(raw) : [];
    return Array.isArray(parsed) ? parsed : [];
  } catch {
    return [];
  }
}

export function AuthProvider({ children }: { children: ReactNode }) {
  const [user, setUser] = useState<UserProfile | null>(null);
  const [loading, setLoading] = useState<boolean>(Boolean(getStoredToken()));
  const [checkedKeys, setCheckedKeys] = useState<string[]>(loadLocalChecklist);

  useEffect(() => {
    const token = getStoredToken();
    if (!token) {
      setLoading(false);
      return;
    }

    api
      .me()
      .then((res) => {
        setUser(res.user);
        setCheckedKeys(res.user.completedChecklistKeys || []);
      })
      .catch(() => {
        setStoredToken(null);
        setUser(null);
      })
      .finally(() => setLoading(false));
  }, []);

  const login = useCallback(async (email: string, password: string) => {
    const res = await api.login({ email, password });
    setStoredToken(res.token);
    setUser(res.user);
    setCheckedKeys(res.user.completedChecklistKeys || []);
  }, []);

  const register = useCallback(
    async (name: string, email: string, password: string) => {
      const res = await api.register({ name, email, password });
      setStoredToken(res.token);
      setUser(res.user);
      setCheckedKeys(res.user.completedChecklistKeys || []);
    },
    []
  );

  const logout = useCallback(() => {
    setStoredToken(null);
    setUser(null);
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

  return (
    <AuthContext.Provider
      value={{
        user,
        loading,
        login,
        register,
        logout,
        toggleChecklistKey,
        isKeyChecked,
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
