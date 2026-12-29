import type {
  AdminExamTagPayload,
  AdminOverviewResponse,
  AdminPastExamPayload,
  AdminQuestionPayload,
  ContactMessageItem,
  ContactPayload,
  ContactResponse,
  ContactStatus,
  ExamQuestionFacetsResponse,
  ExamQuestionsResponse,
  ExamQuestionsSummaryResponse,
  ExamQuestionTagItem,
  OlympiadInfo,
  OlympiadSlug,
  PastExamItem,
  PastExamOlympiadSlug,
  PastExamsResponse,
  QuestionItem,
  QuestionProgressEntry,
  QuestionsResponse,
  SimuladoAttemptItem,
  SimuladoQuestionsResponse,
  SimuladoSubmitPayload,
  SimuladoSubmitResponse,
  StudyTracksSyncPayload,
  StudyTracksSyncResponse,
  UserProfile,
  VideoProgressEntry,
  VideosResponse,
} from "../types";

import {
  fallbackGetExamQuestionFacets,
  fallbackGetExamQuestions,
  fallbackGetExamQuestionsSummary,
  fallbackGetOlympiadExams,
  fallbackGetQuestions,
  fallbackGetSimuladoQuestions,
  fallbackGetVideos,
  fallbackGradeSimuladoAttempt,
} from "./localCatalogFallback";

const API_BASE = "/api";

class ApiRequestError extends Error {
  status: number;
  constructor(message: string, status: number) {
    super(message);
    this.status = status;
  }
}

function shouldUseLocalFallback(error: unknown): boolean {
  if (error instanceof ApiRequestError) {
    return error.status === 404 || error.status >= 500 || error.status === 0;
  }
  return true;
}

async function withCatalogFallback<T>(
  remoteCall: () => Promise<T>,
  fallbackCall: () => Promise<T>
): Promise<T> {
  try {
    return await remoteCall();
  } catch (error) {
    if (shouldUseLocalFallback(error)) {
      return fallbackCall();
    }
    throw error;
  }
}

async function request<T>(path: string, options: RequestInit = {}): Promise<T> {
  const headers = new Headers(options.headers);
  if (!headers.has("Content-Type") && options.body) {
    headers.set("Content-Type", "application/json");
  }

  let response: Response;
  try {
    response = await fetch(`${API_BASE}${path}`, {
      ...options,
      headers,
      credentials: "include",
    });
  } catch {
    throw new ApiRequestError("Não foi possível comunicar com o servidor.", 0);
  }

  if (!response.ok) {
    let message = "Não foi possível comunicar com o servidor.";
    try {
      const data = (await response.json()) as { error?: string };
      if (data.error) message = data.error;
    } catch {
      // keep default message
    }
    throw new ApiRequestError(message, response.status);
  }

  if (response.status === 204) {
    return undefined as T;
  }

  const contentType = response.headers.get("Content-Type") || "";
  if (contentType && !contentType.includes("application/json")) {
    throw new ApiRequestError("Resposta inesperada da API.", 502);
  }

  return (await response.json()) as T;
}

export const api = {
  getOlympiad(slug: OlympiadSlug) {
    return request<OlympiadInfo>(`/olympiads/${slug}`);
  },
  getOlympiadExams(slug: PastExamOlympiadSlug, params: Record<string, string> = {}) {
    const query = new URLSearchParams(params).toString();
    return withCatalogFallback(
      () =>
        request<PastExamsResponse>(
          `/olympiads/${slug}/exams${query ? `?${query}` : ""}`
        ),
      () => fallbackGetOlympiadExams(slug, params)
    );
  },
  getExamQuestions(params: Record<string, string> = {}) {
    const query = new URLSearchParams(params).toString();
    return withCatalogFallback(
      () =>
        request<ExamQuestionsResponse>(
          `/exam-questions${query ? `?${query}` : ""}`
        ),
      () => fallbackGetExamQuestions(params)
    );
  },
  getExamQuestionFacets(params: Record<string, string> = {}) {
    const query = new URLSearchParams(params).toString();
    return withCatalogFallback(
      () =>
        request<ExamQuestionFacetsResponse>(
          `/exam-questions/facets${query ? `?${query}` : ""}`
        ),
      () => fallbackGetExamQuestionFacets(params)
    );
  },
  getExamQuestionsSummary(params: Record<string, string> = {}) {
    const query = new URLSearchParams(params).toString();
    return withCatalogFallback(
      () =>
        request<ExamQuestionsSummaryResponse>(
          `/exam-questions/summary${query ? `?${query}` : ""}`
        ),
      () => fallbackGetExamQuestionsSummary(params)
    );
  },
  getQuestions(params: Record<string, string> = {}) {
    const query = new URLSearchParams(params).toString();
    return withCatalogFallback(
      () =>
        request<QuestionsResponse>(
          `/questions${query ? `?${query}` : ""}`
        ),
      () => fallbackGetQuestions(params)
    );
  },
  getVideos(params: Record<string, string> = {}) {
    const query = new URLSearchParams(params).toString();
    return withCatalogFallback(
      () => request<VideosResponse>(`/videos${query ? `?${query}` : ""}`),
      () => fallbackGetVideos(params)
    );
  },
  saveVideoProgress(entries: VideoProgressEntry[]) {
    return request<{ videoProgress: VideoProgressEntry[] }>("/auth/me/videos", {
      method: "PUT",
      body: JSON.stringify({ entries }),
    });
  },
  saveStudyTracks(payload: StudyTracksSyncPayload) {
    return request<StudyTracksSyncResponse>("/auth/me/tracks", {
      method: "PUT",
      body: JSON.stringify(payload),
    });
  },
  getSimuladoQuestions(params: Record<string, string> = {}) {
    const query = new URLSearchParams(params).toString();
    return withCatalogFallback(
      () =>
        request<SimuladoQuestionsResponse>(
          `/simulados/questions${query ? `?${query}` : ""}`
        ),
      () => fallbackGetSimuladoQuestions(params)
    );
  },
  getSimuladoAttempts() {
    return request<{ items: SimuladoAttemptItem[] }>("/simulados/attempts");
  },
  submitSimuladoAttempt(payload: SimuladoSubmitPayload) {
    return request<SimuladoSubmitResponse>("/simulados/attempts", {
      method: "POST",
      body: JSON.stringify(payload),
    });
  },
  gradeSimuladoAttempt(payload: SimuladoSubmitPayload) {
    return withCatalogFallback(
      () =>
        request<SimuladoSubmitResponse>("/simulados/grade", {
          method: "POST",
          body: JSON.stringify(payload),
        }),
      () => fallbackGradeSimuladoAttempt(payload)
    );
  },
  deleteSimuladoAttempt(id: string) {
    return request<{ ok: boolean }>(`/simulados/attempts/${id}`, {
      method: "DELETE",
    });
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
  // ---------- Painel Administrativo ----------
  adminGetOverview() {
    return request<AdminOverviewResponse>("/admin/overview");
  },
  adminListQuestions(params: Record<string, string> = {}) {
    const query = new URLSearchParams(params).toString();
    return request<{
      items: QuestionItem[];
      total: number;
      page: number;
      limit: number;
      totalPages: number;
    }>(`/admin/questions${query ? `?${query}` : ""}`);
  },
  adminCreateQuestion(payload: AdminQuestionPayload) {
    return request<QuestionItem>("/admin/questions", {
      method: "POST",
      body: JSON.stringify(payload),
    });
  },
  adminUpdateQuestion(id: string, payload: Partial<AdminQuestionPayload>) {
    return request<QuestionItem>(`/admin/questions/${id}`, {
      method: "PATCH",
      body: JSON.stringify(payload),
    });
  },
  adminArchiveQuestion(id: string) {
    return request<{ ok: boolean; item: QuestionItem }>(`/admin/questions/${id}`, {
      method: "DELETE",
    });
  },
  adminUploadQuestionImage(payload: { dataUri: string; name?: string }) {
    return request<{ url: string; publicId: string; width?: number; height?: number }>(
      "/admin/questions/upload-image",
      {
        method: "POST",
        body: JSON.stringify(payload),
      }
    );
  },
  adminListPastExams(params: Record<string, string> = {}) {
    const query = new URLSearchParams(params).toString();
    return request<{ items: PastExamItem[]; total: number }>(
      `/admin/past-exams${query ? `?${query}` : ""}`
    );
  },
  adminCreatePastExam(payload: AdminPastExamPayload) {
    return request<PastExamItem>("/admin/past-exams", {
      method: "POST",
      body: JSON.stringify(payload),
    });
  },
  adminUpdatePastExam(id: string, payload: Partial<AdminPastExamPayload>) {
    return request<PastExamItem>(`/admin/past-exams/${id}`, {
      method: "PATCH",
      body: JSON.stringify(payload),
    });
  },
  adminDeletePastExam(id: string) {
    return request<void>(`/admin/past-exams/${id}`, {
      method: "DELETE",
    });
  },
  adminListExamTags(params: Record<string, string> = {}) {
    const query = new URLSearchParams(params).toString();
    return request<{ items: ExamQuestionTagItem[]; total: number }>(
      `/admin/exam-questions${query ? `?${query}` : ""}`
    );
  },
  adminCreateExamTag(payload: AdminExamTagPayload) {
    return request<ExamQuestionTagItem>("/admin/exam-questions", {
      method: "POST",
      body: JSON.stringify(payload),
    });
  },
  adminUpdateExamTag(id: string, payload: Partial<AdminExamTagPayload>) {
    return request<ExamQuestionTagItem>(`/admin/exam-questions/${id}`, {
      method: "PATCH",
      body: JSON.stringify(payload),
    });
  },
  adminDeleteExamTag(id: string) {
    return request<void>(`/admin/exam-questions/${id}`, {
      method: "DELETE",
    });
  },
  adminListContacts(params: Record<string, string> = {}) {
    const query = new URLSearchParams(params).toString();
    return request<{ items: ContactMessageItem[]; total: number }>(
      `/admin/contact${query ? `?${query}` : ""}`
    );
  },
  adminUpdateContact(
    id: string,
    payload: { status?: ContactStatus; adminNote?: string }
  ) {
    return request<ContactMessageItem>(`/admin/contact/${id}`, {
      method: "PATCH",
      body: JSON.stringify(payload),
    });
  },
};
