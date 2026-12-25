import type {
  ExamQuestionFacetsResponse,
  ExamQuestionsResponse,
  ExamQuestionsSummaryResponse,
  OlympiadInfo,
  OlympiadSlug,
  PastExamOlympiadSlug,
  PastExamsResponse,
  QuestionItem,
  UserProfile,
} from "../types";

const API_BASE = "/api";
const TOKEN_KEY = "preparolimpia_token";

export function getStoredToken(): string | null {
  try {
    return localStorage.getItem(TOKEN_KEY);
  } catch {
    return null;
  }
}

export function setStoredToken(token: string | null): void {
  try {
    if (token) {
      localStorage.setItem(TOKEN_KEY, token);
    } else {
      localStorage.removeItem(TOKEN_KEY);
    }
  } catch {
    // Ignore storage errors
  }
}

async function request<T>(path: string, options: RequestInit = {}): Promise<T> {
  const token = getStoredToken();
  const headers = new Headers(options.headers);
  if (!headers.has("Content-Type") && options.body) {
    headers.set("Content-Type", "application/json");
  }
  if (token) {
    headers.set("Authorization", `Bearer ${token}`);
  }

  const response = await fetch(`${API_BASE}${path}`, {
    ...options,
    headers,
  });

  if (!response.ok) {
    let message = "Não foi possível comunicar com o servidor.";
    try {
      const data = (await response.json()) as { error?: string };
      if (data.error) message = data.error;
    } catch {
      // keep default message
    }
    throw new Error(message);
  }

  if (response.status === 204) {
    return undefined as T;
  }

  return (await response.json()) as T;
}

export const api = {
  getOlympiad(slug: OlympiadSlug) {
    return request<OlympiadInfo>(`/olympiads/${slug}`);
  },
  getOlympiadExams(slug: PastExamOlympiadSlug, params: Record<string, string> = {}) {
    const query = new URLSearchParams(params).toString();
    return request<PastExamsResponse>(
      `/olympiads/${slug}/exams${query ? `?${query}` : ""}`
    );
  },
  getExamQuestions(params: Record<string, string> = {}) {
    const query = new URLSearchParams(params).toString();
    return request<ExamQuestionsResponse>(
      `/exam-questions${query ? `?${query}` : ""}`
    );
  },
  getExamQuestionFacets(params: Record<string, string> = {}) {
    const query = new URLSearchParams(params).toString();
    return request<ExamQuestionFacetsResponse>(
      `/exam-questions/facets${query ? `?${query}` : ""}`
    );
  },
  getExamQuestionsSummary() {
    return request<ExamQuestionsSummaryResponse>("/exam-questions/summary");
  },
  getQuestions(params: Record<string, string> = {}) {
    const query = new URLSearchParams(params).toString();
    return request<{ items: QuestionItem[]; total: number }>(
      `/questions${query ? `?${query}` : ""}`
    );
  },
  register(payload: { name: string; email: string; password: string }) {
    return request<{ token: string; user: UserProfile }>("/auth/register", {
      method: "POST",
      body: JSON.stringify(payload),
    });
  },
  login(payload: { email: string; password: string }) {
    return request<{ token: string; user: UserProfile }>("/auth/login", {
      method: "POST",
      body: JSON.stringify(payload),
    });
  },
  me() {
    return request<{ user: UserProfile }>("/auth/me");
  },
  saveChecklist(keys: string[]) {
    return request<{ completedChecklistKeys: string[] }>("/auth/me/checklist", {
      method: "PUT",
      body: JSON.stringify({ keys }),
    });
  },
};
