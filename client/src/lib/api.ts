import type {
  ContactPayload,
  ContactResponse,
  ExamQuestionFacetsResponse,
  ExamQuestionsResponse,
  ExamQuestionsSummaryResponse,
  OlympiadInfo,
  OlympiadSlug,
  PastExamOlympiadSlug,
  PastExamsResponse,
  QuestionProgressEntry,
  QuestionsResponse,
  UserProfile,
} from "../types";

const API_BASE = "/api";

async function request<T>(path: string, options: RequestInit = {}): Promise<T> {
  const headers = new Headers(options.headers);
  if (!headers.has("Content-Type") && options.body) {
    headers.set("Content-Type", "application/json");
  }

  const response = await fetch(`${API_BASE}${path}`, {
    ...options,
    headers,
    credentials: "include",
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
  getExamQuestionsSummary(params: Record<string, string> = {}) {
    const query = new URLSearchParams(params).toString();
    return request<ExamQuestionsSummaryResponse>(
      `/exam-questions/summary${query ? `?${query}` : ""}`
    );
  },
  getQuestions(params: Record<string, string> = {}) {
    const query = new URLSearchParams(params).toString();
    return request<QuestionsResponse>(
      `/questions${query ? `?${query}` : ""}`
    );
  },
  register(payload: {
    name: string;
    email: string;
    password: string;
    turnstileToken?: string;
  }) {
    return request<{ user: UserProfile }>("/auth/register", {
      method: "POST",
      body: JSON.stringify(payload),
    });
  },
  login(payload: { email: string; password: string; turnstileToken?: string }) {
    return request<{ user: UserProfile }>("/auth/login", {
      method: "POST",
      body: JSON.stringify(payload),
    });
  },
  logout() {
    return request<{ ok: boolean }>("/auth/logout", {
      method: "POST",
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
  saveQuestionProgress(entries: QuestionProgressEntry[]) {
    return request<{ questionProgress: QuestionProgressEntry[] }>(
      "/auth/me/progress",
      {
        method: "PUT",
        body: JSON.stringify({ entries }),
      }
    );
  },
  submitContact(payload: ContactPayload) {
    return request<ContactResponse>("/contact", {
      method: "POST",
      body: JSON.stringify(payload),
    });
  },
};
