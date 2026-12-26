import { z } from "zod";
import {
  SIMULADO_DIFFICULTIES,
  SIMULADO_OLYMPIADS,
} from "../models/SimuladoAttempt.js";
import { sanitizeText } from "./security.js";

export const submitSimuladoAttemptSchema = z.object({
  title: z.string().trim().min(3, "Título muito curto.").max(140),
  olympiad: z.enum(SIMULADO_OLYMPIADS),
  level: z.string().trim().max(60).optional().default(""),
  difficulty: z.enum(SIMULADO_DIFFICULTIES).optional().default("todas"),
  questionIds: z
    .array(
      z
        .string()
        .trim()
        .regex(/^[a-fA-F0-9]{24}$/, "ID de questão inválido.")
    )
    .min(1, "O simulado precisa de pelo menos 1 questão.")
    .max(50, "O simulado aceita no máximo 50 questões."),
  answers: z
    .array(
      z.object({
        questionId: z
          .string()
          .trim()
          .regex(/^[a-fA-F0-9]{24}$/, "ID de questão inválido."),
        selectedOption: z
          .string()
          .trim()
          .max(4)
          .regex(/^[a-zA-Z0-9]*$/, "Alternativa inválida.")
          .default(""),
      })
    )
    .max(50)
    .default([]),
  timerEnabled: z.boolean().optional().default(false),
  timeLimitSeconds: z.number().int().min(60).max(14400).nullable().optional().default(null),
  elapsedSeconds: z.number().int().min(0).max(86400).optional().default(0),
});

export interface ScoredAnswerEntry {
  questionId: string;
  selectedOption: string;
  correct: boolean;
  topic: string;
  difficulty: "facil" | "medio" | "dificil";
}

export function computeSimuladoBreakdown(answers: ScoredAnswerEntry[]) {
  const totalQuestions = answers.length;
  const correctCount = answers.filter((a) => a.correct).length;
  const accuracyPercent =
    totalQuestions > 0 ? Math.round((correctCount / totalQuestions) * 100) : 0;

  const topicMap = new Map<string, { total: number; correct: number }>();
  const diffMap = new Map<
    "facil" | "medio" | "dificil",
    { total: number; correct: number }
  >();

  for (const ans of answers) {
    const t = topicMap.get(ans.topic) || { total: 0, correct: 0 };
    t.total += 1;
    if (ans.correct) t.correct += 1;
    topicMap.set(ans.topic, t);

    const d = diffMap.get(ans.difficulty) || { total: 0, correct: 0 };
    d.total += 1;
    if (ans.correct) d.correct += 1;
    diffMap.set(ans.difficulty, d);
  }

  const byTopic = Array.from(topicMap.entries())
    .map(([topic, stats]) => ({
      topic,
      total: stats.total,
      correct: stats.correct,
      accuracyPercent: Math.round((stats.correct / stats.total) * 100),
    }))
    .sort((a, b) => a.topic.localeCompare(b.topic, "pt-BR"));

  const diffOrder: Array<"facil" | "medio" | "dificil"> = [
    "facil",
    "medio",
    "dificil",
  ];
  const byDifficulty = diffOrder
    .filter((diff) => diffMap.has(diff))
    .map((difficulty) => {
      const stats = diffMap.get(difficulty)!;
      return {
        difficulty,
        total: stats.total,
        correct: stats.correct,
        accuracyPercent: Math.round((stats.correct / stats.total) * 100),
      };
    });

  return {
    totalQuestions,
    correctCount,
    accuracyPercent,
    byTopic,
    byDifficulty,
  };
}

export function sanitizeSimuladoTitle(title: string): string {
  return sanitizeText(title).slice(0, 140) || "Simulado PreparOlímpia";
}
