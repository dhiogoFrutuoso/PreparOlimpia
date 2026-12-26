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
    nickname?: string;
    email: string;
    password: string;
    turnstileToken?: string;
  }) {
    return request<{ user: UserProfile; emailVerificationSent?: boolean }>(
      "/auth/register",
      {
        method: "POST",
        body: JSON.stringify(payload),
      }
    );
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
  updateProfile(payload: { name?: string; nickname?: string }) {
    return request<{ user: UserProfile }>("/auth/me", {
      method: "PATCH",
      body: JSON.stringify(payload),
    });
  },
  async exportMyData(): Promise<{ blob: Blob; filename: string }> {
    const response = await fetch(`${API_BASE}/auth/me/export`, {
      method: "GET",
      credentials: "include",
    });

    if (!response.ok) {
      let message = "Não foi possível exportar seus dados.";
      try {
        const data = (await response.json()) as { error?: string };
        if (data.error) message = data.error;
      } catch {
        // keep default message
      }
      throw new Error(message);
    }

    const disposition = response.headers.get("Content-Disposition") || "";
    const filenameMatch = /filename="?([^";]+)"?/i.exec(disposition);
    const filename =
      filenameMatch?.[1] ||
      `preparolimpia-dados-${new Date().toISOString().slice(0, 10)}.json`;
    const blob = await response.blob();
    return { blob, filename };
  },
  deleteAccount(payload: { password: string; confirmation: string }) {
    return request<{ ok: boolean; message: string }>("/auth/me", {
      method: "DELETE",
      body: JSON.stringify(payload),
    });
  },
  forgotPassword(payload: { email: string; turnstileToken?: string }) {
    return request<{ ok: boolean; message: string }>("/auth/forgot-password", {
      method: "POST",
      body: JSON.stringify(payload),
    });
  },
  resetPassword(payload: { token: string; password: string }) {
    return request<{ ok: boolean; message: string }>("/auth/reset-password", {
      method: "POST",
      body: JSON.stringify(payload),
    });
  },
  verifyEmail(payload: { token: string }) {
    return request<{ ok: boolean; message: string }>("/auth/verify-email", {
      method: "POST",
      body: JSON.stringify(payload),
    });
  },
  resendVerification() {
    return request<{
      ok: boolean;
      sent?: boolean;
      alreadyVerified?: boolean;
      message: string;
    }>("/auth/resend-verification", {
      method: "POST",
    });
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
