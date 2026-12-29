import authorQuestionsRaw from "./seeds/authorQuestions.json" with { type: "json" };

export interface AuthorQuestionSeedItem {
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
  difficulty: "facil" | "medio" | "dificil";
  type: "multipla_escolha" | "dissertativa";
  options: Array<{ label: string; text: string }>;
  correctOption?: string;
  hint?: string;
  authorSolution?: string;
  figure?: {
    url: string;
    alt: string;
    caption?: string;
  } | null;
  isOriginal: boolean;
  sourceNote: string;
  published: boolean;
}

// Questões 100% originais/autorais revisadas matematicamente.
export const AUTHOR_QUESTIONS_SEED: AuthorQuestionSeedItem[] =
  authorQuestionsRaw as AuthorQuestionSeedItem[];
