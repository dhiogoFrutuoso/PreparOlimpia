export type OlympiadSlug = "mandacaru" | "canguru" | "obmep" | "obm";

export type PastExamOlympiadSlug =
  | "mandacaru"
  | "canguru"
  | "obmep"
  | "obm"
  | "oba"
  | "obafog";

export type MathTopicSlug =
  | "algebra"
  | "geometria"
  | "combinatoria"
  | "teoria-dos-numeros"
  | "logica"
  | "probabilidade-estatistica";

export type QuestionDifficulty = "facil" | "medio" | "dificil";

export interface OlympiadLevel {
  label: string;
  grades: string;
  badge?: string;
}

export interface OlympiadLink {
  label: string;
  url: string;
  primary?: boolean;
}

export interface OlympiadInfo {
  slug: OlympiadSlug;
  group: "nivel-1" | "nivel-2" | "nivel-3";
  eyebrow: string;
  title: string;
  subtitle: string;
  description: string;
  copyrightNote: string;
  levels: OlympiadLevel[];
  tips: string[];
  links: OlympiadLink[];
}

export interface UserProfile {
  id: string;
  name: string;
  email: string;
  role: "student" | "admin";
  completedChecklistKeys: string[];
}

export interface QuestionOption {
  label: string;
  text: string;
}

export interface QuestionItem {
  _id: string;
  title: string;
  statement: string;
  olympiad: OlympiadSlug | "geral";
  level: string;
  topic: string;
  difficulty: QuestionDifficulty;
  type: "multipla_escolha" | "dissertativa";
  options: QuestionOption[];
  correctOption?: string;
  authorSolution?: string;
  isOriginal: boolean;
  sourceNote: string;
}

export interface PastExamItem {
  _id: string;
  olympiad: PastExamOlympiadSlug;
  year: number;
  edition?: string;
  phase: string;
  level: string;
  variant?: string;
  examPdfUrl: string;
  answerKeyUrl?: string;
  solutionUrl?: string;
  officialPortalUrl: string;
}

export interface PastExamsResponse {
  olympiad: PastExamOlympiadSlug;
  items: PastExamItem[];
  total: number;
  filters: {
    years: number[];
    levels: string[];
    phases: string[];
  };
}

export interface ExamQuestionTagItem {
  _id: string;
  pastExamId?: string | null;
  olympiad: PastExamOlympiadSlug;
  year: number;
  phase: string;
  level: string;
  questionNumber: number;
  title: string;
  summary?: string;
  topic: MathTopicSlug;
  subtopics: string[];
  difficulty: QuestionDifficulty;
  examPdfUrl: string;
  answerKeyUrl?: string;
  solutionUrl?: string;
  officialPortalUrl?: string;
}

export interface ExamFacetOption<T extends string | number = string> {
  value: T;
  count: number;
}

export interface ExamQuestionFacets {
  olympiads: ExamFacetOption<string>[];
  years: ExamFacetOption<number>[];
  levels: ExamFacetOption<string>[];
  phases: ExamFacetOption<string>[];
  topics: ExamFacetOption<string>[];
  difficulties: ExamFacetOption<string>[];
}

export interface ExamQuestionFacetsResponse {
  total: number;
  facets: ExamQuestionFacets;
  filters: {
    olympiads: string[];
    years: number[];
    levels: string[];
    phases: string[];
    topics: string[];
    difficulties: string[];
  };
}

export interface ExamQuestionsResponse {
  items: ExamQuestionTagItem[];
  total: number;
  returned?: number;
  facets?: ExamQuestionFacets;
  filters: {
    years: number[];
    levels: string[];
    olympiads: string[];
    phases?: string[];
    topics?: string[];
    difficulties?: string[];
  };
}

export interface ExamQuestionsSummaryResponse {
  counts: Record<string, number>;
  total: number;
}

export type ContactSubject =
  | "duvida"
  | "sugestao"
  | "link-quebrado"
  | "privacidade-lgpd"
  | "outro";

export interface ContactPayload {
  name: string;
  email: string;
  subject: ContactSubject;
  message: string;
  consentLgpd: boolean;
  website?: string;
  turnstileToken?: string;
}

export interface ContactResponse {
  ok: boolean;
  message: string;
}
