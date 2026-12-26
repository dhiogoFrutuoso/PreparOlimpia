import type {
  ExamArea,
  ExamTopicSlug,
  QuestionDifficulty,
} from "../models/ExamQuestionTag.js";
import type { PastExamOlympiad } from "../models/PastExam.js";
import pastExamsRaw from "./seeds/pastExams.json" with { type: "json" };
import questionTagsRaw from "./seeds/questionTags.json" with { type: "json" };

export interface PastExamSeedItem {
  olympiad: PastExamOlympiad;
  year: number;
  edition: string;
  phase: string;
  level: string;
  variant: string;
  examPdfUrl: string;
  answerKeyUrl: string;
  solutionUrl: string;
  officialPortalUrl: string;
}

export interface ExamQuestionTagSeedItem {
  area?: ExamArea;
  olympiad: PastExamOlympiad;
  year: number;
  phase: string;
  level: string;
  variant?: string;
  questionNumber: number;
  title: string;
  summary: string;
  topic: ExamTopicSlug;
  subtopics: string[];
  difficulty: QuestionDifficulty;
  examPdfUrl: string;
  answerKeyUrl: string;
  solutionUrl: string;
  officialPortalUrl: string;
}

// Provas oficiais coletadas via `npm --prefix server run collect:exams`
// diretamente dos portais oficiais: OBMEP, OBM, Canguru, Mandacaru, OBA e OBAFOG.
export const PAST_EXAMS_SEED: PastExamSeedItem[] = pastExamsRaw as PastExamSeedItem[];

// Questões mapeadas em conformidade com direitos autorais (seeds/questionTags.json):
// nenhum enunciado oficial é copiado; apenas metadados, tema, dificuldade e link oficial.
export const EXAM_QUESTION_TAGS_SEED: ExamQuestionTagSeedItem[] =
  questionTagsRaw as ExamQuestionTagSeedItem[];
