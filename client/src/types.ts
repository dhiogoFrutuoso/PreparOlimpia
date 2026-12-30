export type OlympiadSlug =
  | "mandacaru"
  | "canguru"
  | "obmep"
  | "obm"
  | "cactus"
  | "omif"
  | "oba"
  | "obafog";

export type QuestionCategorySlug =
  | OlympiadSlug
  | "enem"
  | "vestibulares"
  | "concursos"
  | "geral";

export type PastExamOlympiadSlug = OlympiadSlug;

export type ExamArea = "matematica" | "astronomia" | "astronautica";

export type MathTopicSlug =
  | "algebra"
  | "geometria"
  | "combinatoria"
  | "teoria-dos-numeros"
  | "logica"
  | "probabilidade-estatistica";

export type ObaTopicSlug =
  | "astronomia-base"
  | "astronomia-aprofundamento"
  | "astronomia-ensino-medio"
  | "astronautica-base"
  | "astronautica-aprofundamento"
  | "astronautica-ensino-medio";

export type ExamTopicSlug = MathTopicSlug | ObaTopicSlug;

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
  group: "nivel-1" | "nivel-2" | "nivel-3" | "astronomia";
  subjectLabel?: string;
  eyebrow: string;
  title: string;
  subtitle: string;
  description: string;
  copyrightNote: string;
  pastExamsCtaLabel?: string;
  activitiesLink?: {
    label: string;
    to: string;
  };
  levels: OlympiadLevel[];
  tips: string[];
  links: OlympiadLink[];
}

export interface QuestionProgressEntry {
  questionId: string;
  selectedOption?: string;
  correct: boolean;
  selfAssessed?: boolean;
  answeredAt: string;
}

export interface VideoProgressEntry {
  videoId: string;
  watched: boolean;
  saved: boolean;
  updatedAt: string;
}

export type StudyTrackStatus = "active" | "paused" | "completed";
export type StudyTrackArea = "matematica" | "astronomia";
export type StudyStepKind = "teoria" | "videoaula" | "questoes" | "simulado";

export interface StudyTrackStep {
  id: string;
  kind: StudyStepKind;
  title: string;
  description: string;
  estimatedMinutes: number;
  to: string;
  topic?: string;
}

export interface StudyTrackModule {
  id: string;
  weekRange: string;
  title: string;
  summary: string;
  steps: StudyTrackStep[];
}

export interface StudyTrack {
  id: string;
  olympiad: OlympiadSlug;
  area: StudyTrackArea;
  title: string;
  subtitle: string;
  audience: string;
  durationWeeks: number;
  levelLabel: string;
  description: string;
  modules: StudyTrackModule[];
}

export interface TrackProgressEntry {
  trackId: string;
  status: StudyTrackStatus;
  completedStepIds: string[];
  startedAt: string;
  updatedAt: string;
  lastActivityAt?: string | null;
}

export interface StudyGoals {
  weeklyQuestionsTarget: number;
  weeklyVideosTarget: number;
  weeklyModulesTarget: number;
  timezone: string;
}

export interface StudyTracksSyncPayload {
  tracks?: TrackProgressEntry[];
  goals?: StudyGoals;
  activityDates?: string[];
}

export interface StudyTracksSyncResponse {
  trackProgress: TrackProgressEntry[];
  studyGoals: StudyGoals;
  studyActivityDates: string[];
}

export interface UserProfile {
  id: string;
  name: string;
  nickname?: string;
  email: string;
  role: "student" | "admin";
  emailVerified?: boolean;
  createdAt?: string;
  completedChecklistKeys: string[];
  questionProgress?: QuestionProgressEntry[];
  videoProgress?: VideoProgressEntry[];
  trackProgress?: TrackProgressEntry[];
  studyGoals?: StudyGoals;
  studyActivityDates?: string[];
}

export interface QuestionOption {
  label: string;
  text: string;
}

export interface QuestionFigure {
  url: string;
  alt: string;
  caption?: string;
}

export interface QuestionItem {
  _id: string;
  title: string;
  statement: string;
  olympiad: QuestionCategorySlug;
  level: string;
  topic: string;
  subtopic?: string;
  competency?: string;
  difficulty: QuestionDifficulty;
  type: "multipla_escolha" | "dissertativa";
  options: QuestionOption[];
  correctOption?: string;
  hint?: string;
  authorSolution?: string;
  figure?: QuestionFigure | null;
  isOriginal: boolean;
  sourceNote: string;
  published?: boolean;
  deletedAt?: string | null;
  createdAt?: string;
  updatedAt?: string;
}

export interface QuestionsResponse {
  items: QuestionItem[];
  total: number;
  page?: number;
  limit?: number;
  totalPages?: number;
  hasMore?: boolean;
  filters?: {
    olympiads: string[];
    topics: string[];
    subtopics?: string[];
    competencies?: string[];
    levels: string[];
    difficulties: string[];
  };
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
  area?: ExamArea;
  olympiad: PastExamOlympiadSlug;
  year: number;
  phase: string;
  level: string;
  questionNumber: number;
  title: string;
  summary?: string;
  topic: ExamTopicSlug;
  subtopics: string[];
  difficulty: QuestionDifficulty;
  examPdfUrl: string;
  answerKeyUrl?: string;
  solutionUrl?: string;
  officialPortalUrl?: string;
  published?: boolean;
}

export interface ExamFacetOption<T extends string | number = string> {
  value: T;
  count: number;
}

export interface ExamQuestionFacets {
  areas?: ExamFacetOption<string>[];
  olympiads: ExamFacetOption<string>[];
  years: ExamFacetOption<number>[];
  levels: ExamFacetOption<string>[];
  phases: ExamFacetOption<string>[];
  topics: ExamFacetOption<string>[];
  subtopics?: ExamFacetOption<string>[];
  difficulties: ExamFacetOption<string>[];
}

export interface ExamQuestionFacetsResponse {
  total: number;
  facets: ExamQuestionFacets;
  filters: {
    areas?: string[];
    olympiads: string[];
    years: number[];
    levels: string[];
    phases: string[];
    topics: string[];
    subtopics?: string[];
    difficulties: string[];
  };
}

export interface ExamQuestionsResponse {
  items: ExamQuestionTagItem[];
  total: number;
  returned?: number;
  skip?: number;
  limit?: number;
  hasMore?: boolean;
  facets?: ExamQuestionFacets;
  filters: {
    areas?: string[];
    years: number[];
    levels: string[];
    olympiads: string[];
    phases?: string[];
    topics?: string[];
    subtopics?: string[];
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
  | "erro-questao"
  | "link-quebrado"
  | "takedown"
  | "privacidade-lgpd"
  | "outro";

export type ContactStatus = "new" | "in_review" | "resolved" | "reviewed";

export interface ContactMessageItem {
  _id: string;
  name: string;
  email: string;
  subject: ContactSubject;
  message: string;
  consentLgpd: boolean;
  status: ContactStatus;
  adminNote?: string;
  createdAt: string;
  updatedAt?: string;
}

export interface AdminOverviewResponse {
  questions: {
    published: number;
    draft: number;
    deleted: number;
  };
  pastExams: number;
  examTags: number;
  contacts: {
    new: number;
    inReview: number;
    resolved: number;
  };
  cloudinaryConfigured: boolean;
}

export interface AdminQuestionPayload {
  title: string;
  statement: string;
  olympiad:
    | "mandacaru"
    | "canguru"
    | "obmep"
    | "obm"
    | "cactus"
    | "omif"
    | "oba"
    | "enem"
    | "vestibulares"
    | "concursos"
    | "geral";
  level: string;
  topic: string;
  subtopic?: string;
  competency?: string;
  difficulty: QuestionDifficulty;
  type: "multipla_escolha" | "dissertativa";
  options: QuestionOption[];
  correctOption?: string;
  hint?: string;
  authorSolution?: string;
  figure?: QuestionFigure | null;
  isOriginal?: boolean;
  sourceNote?: string;
  published?: boolean;
  restore?: boolean;
}

export interface AdminPastExamPayload {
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
  published?: boolean;
}

export interface AdminExamTagPayload {
  pastExamId?: string | null;
  area: ExamArea;
  olympiad: PastExamOlympiadSlug;
  year: number;
  phase: string;
  level: string;
  questionNumber: number;
  title: string;
  summary?: string;
  topic: ExamTopicSlug;
  subtopics: string[];
  difficulty: QuestionDifficulty;
  examPdfUrl: string;
  answerKeyUrl?: string;
  solutionUrl?: string;
  officialPortalUrl?: string;
  published?: boolean;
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
  published?: boolean;
}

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

export type VideoPlatform = "portal-obmep" | "youtube" | "khan-academy" | "outro";
export type VideoFormat = "aula" | "curso";
export type VideoDurationBucket = "curta" | "media" | "longa";

export interface VideoLessonItem {
  _id: string;
  title: string;
  description: string;
  url: string;
  platform: VideoPlatform;
  author: string;
  authorUrl?: string;
  area: ExamArea;
  topic: string;
  olympiads: string[];
  difficulty: QuestionDifficulty;
  format: VideoFormat;
  durationMinutes: number;
  language?: string;
  published?: boolean;
}

export interface VideosResponse {
  items: VideoLessonItem[];
  total: number;
  page: number;
  limit: number;
  totalPages: number;
  hasMore?: boolean;
  filters?: {
    topics: string[];
    platforms: VideoPlatform[];
    formats: VideoFormat[];
    difficulties: QuestionDifficulty[];
    areas: ExamArea[];
    olympiads: string[];
  };
}

export type SimuladoOlympiadMode =
  | "mandacaru"
  | "canguru"
  | "obmep"
  | "obm"
  | "cactus"
  | "omif"
  | "oba"
  | "enem"
  | "vestibulares"
  | "concursos"
  | "geral"
  | "misto";

export interface SimuladoQuestionReview {
  questionId: string;
  correctOption: string;
  hint: string;
  authorSolution: string;
}

export interface SimuladoSubmitResponse {
  attempt: SimuladoAttemptItem;
  review?: SimuladoQuestionReview[];
}

export interface SimuladoQuestionsResponse {
  items: QuestionItem[];
  totalAvailable: number;
  requested: number;
}

export interface SimuladoAnswerItem {
  questionId: string;
  selectedOption: string;
  correct: boolean;
  topic: string;
  difficulty: QuestionDifficulty;
}

export interface SimuladoTopicBreakdown {
  topic: string;
  total: number;
  correct: number;
  accuracyPercent: number;
}

export interface SimuladoDifficultyBreakdown {
  difficulty: QuestionDifficulty;
  total: number;
  correct: number;
  accuracyPercent: number;
}

export interface SimuladoAttemptItem {
  _id: string;
  title: string;
  olympiad: SimuladoOlympiadMode;
  level?: string;
  difficulty: "todas" | QuestionDifficulty;
  questionIds: string[];
  answers: SimuladoAnswerItem[];
  totalQuestions: number;
  correctCount: number;
  accuracyPercent: number;
  timerEnabled: boolean;
  timeLimitSeconds: number | null;
  elapsedSeconds: number;
  byTopic: SimuladoTopicBreakdown[];
  byDifficulty: SimuladoDifficultyBreakdown[];
  completedAt: string;
}

export interface SimuladoSubmitPayload {
  title: string;
  olympiad: SimuladoOlympiadMode;
  level?: string;
  difficulty?: "todas" | QuestionDifficulty;
  questionIds: string[];
  answers: Array<{ questionId: string; selectedOption: string }>;
  timerEnabled?: boolean;
  timeLimitSeconds?: number | null;
  elapsedSeconds?: number;
}
