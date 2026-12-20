export type OlympiadSlug = "mandacaru" | "canguru" | "obmep" | "obm";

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
  difficulty: "facil" | "medio" | "dificil";
  type: "multipla_escolha" | "dissertativa";
  options: QuestionOption[];
  correctOption?: string;
  authorSolution?: string;
  isOriginal: boolean;
  sourceNote: string;
}
