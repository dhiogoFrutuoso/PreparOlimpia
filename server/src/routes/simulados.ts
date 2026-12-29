import { Router } from "express";
import mongoose from "mongoose";
import { QUESTION_DIFFICULTY_VALUES } from "../lib/questionSchemas.js";
import { sanitizeText } from "../lib/security.js";
import {
  computeSimuladoBreakdown,
  sanitizeSimuladoTitle,
  submitSimuladoAttemptSchema,
  type ScoredAnswerEntry,
} from "../lib/simuladoSchemas.js";
import {
  hasLiveDatabase,
  querySeedSimuladoQuestions,
  scoreSeedSimuladoSubmission,
} from "../lib/seedCatalogFallback.js";
import {
  requireAuth,
  requireDatabase,
  type AuthenticatedRequest,
} from "../middleware/auth.js";
import { apiWriteLimiter } from "../middleware/rateLimit.js";
import { Question } from "../models/Question.js";
import {
  SIMULADO_OLYMPIADS,
  SimuladoAttempt,
} from "../models/SimuladoAttempt.js";

export const simuladosRouter = Router();

const NOT_DELETED_CLAUSE = {
  $or: [{ deletedAt: null }, { deletedAt: { $exists: false } }],
};

function parsePositiveInt(
  raw: unknown,
  fallback: number,
  min: number,
  max: number
): number | null {
  if (raw === undefined || raw === null || raw === "") return fallback;
  if (typeof raw !== "string") return null;
  if (!/^\d+$/.test(raw.trim())) return null;
  const value = Number.parseInt(raw.trim(), 10);
  if (!Number.isFinite(value) || value < min || value > max) return null;
  return value;
}

function shuffleArray<T>(list: T[]): T[] {
  const copy = [...list];
  for (let i = copy.length - 1; i > 0; i -= 1) {
    const j = Math.floor(Math.random() * (i + 1));
    [copy[i], copy[j]] = [copy[j], copy[i]];
  }
  return copy;
}

interface SimuladoQuestionReviewItem {
  questionId: string;
  correctOption: string;
  hint: string;
  authorSolution: string;
}

async function scoreSimuladoSubmission(data: {
  questionIds: string[];
  answers: Array<{ questionId: string; selectedOption: string }>;
}): Promise<{
  scoredAnswers: ScoredAnswerEntry[];
  review: SimuladoQuestionReviewItem[];
}> {
  const uniqueIds = Array.from(new Set(data.questionIds));
  const questions = await Question.find({
    _id: { $in: uniqueIds },
    published: true,
    ...NOT_DELETED_CLAUSE,
  }).lean();

  const byId = new Map<string, (typeof questions)[number]>();
  for (const q of questions) {
    byId.set(String(q._id), q);
  }

  const selectedMap = new Map<string, string>();
  for (const ans of data.answers) {
    selectedMap.set(ans.questionId, ans.selectedOption.trim().toUpperCase());
  }

  const scoredAnswers: ScoredAnswerEntry[] = [];
  const review: SimuladoQuestionReviewItem[] = [];

  for (const qId of uniqueIds) {
    const q = byId.get(qId);
    if (!q) continue;
    const chosen = selectedMap.get(qId) || "";
    const correctOpt = (q.correctOption || "").trim().toUpperCase();
    const isCorrect = Boolean(chosen && correctOpt && chosen === correctOpt);
    const difficulty =
      q.difficulty === "facil" || q.difficulty === "dificil"
        ? q.difficulty
        : "medio";
    scoredAnswers.push({
      questionId: qId,
      selectedOption: chosen,
      correct: isCorrect,
      topic: q.topic || "geral",
      difficulty,
    });
    review.push({
      questionId: qId,
      correctOption: correctOpt,
      hint: q.hint || "",
      authorSolution: q.authorSolution || "",
    });
  }

  return { scoredAnswers, review };
}

// Public endpoint to assemble a timed simulado from published ORIGINAL multiple-choice questions
simuladosRouter.get("/questions", async (req, res) => {
  const filter: Record<string, unknown> = {
    published: true,
    isOriginal: { $ne: false },
    type: "multipla_escolha",
    correctOption: { $exists: true, $nin: ["", null] },
    ...NOT_DELETED_CLAUSE,
  };

  let olympiadParam: string | undefined;
  let topicParam: string | undefined;
  let levelParam: string | undefined;
  let difficultyParam: string | undefined;

  if (typeof req.query.olympiad === "string" && req.query.olympiad.trim()) {
    const olympiad = req.query.olympiad.trim().toLowerCase();
    if (!(SIMULADO_OLYMPIADS as readonly string[]).includes(olympiad)) {
      res.status(400).json({ error: "Olimpíada inválida." });
      return;
    }
    olympiadParam = olympiad;
    if (olympiad !== "misto") {
      filter.olympiad = olympiad;
    }
  }

  if (typeof req.query.topic === "string" && req.query.topic.trim()) {
    topicParam = sanitizeText(req.query.topic).slice(0, 80);
    filter.topic = topicParam;
  }

  if (typeof req.query.level === "string" && req.query.level.trim()) {
    levelParam = sanitizeText(req.query.level).slice(0, 60);
    filter.level = levelParam;
  }

  if (typeof req.query.difficulty === "string" && req.query.difficulty.trim()) {
    const difficulty = req.query.difficulty.trim().toLowerCase();
    if (
      difficulty !== "todas" &&
      !(QUESTION_DIFFICULTY_VALUES as readonly string[]).includes(difficulty)
    ) {
      res.status(400).json({ error: "Dificuldade inválida." });
      return;
    }
    difficultyParam = difficulty;
    if (difficulty !== "todas") {
      filter.difficulty = difficulty;
    }
  }

  const count = parsePositiveInt(req.query.count, 5, 1, 30);
  if (count === null) {
    res.status(400).json({ error: "Quantidade de questões inválida (1 a 30)." });
    return;
  }

  if (!(await hasLiveDatabase())) {
    res.json(
      querySeedSimuladoQuestions({
        olympiad: olympiadParam,
        topic: topicParam,
        level: levelParam,
        difficulty: difficultyParam,
        count,
      })
    );
    return;
  }

  const pool = await Question.find(filter)
    .select("-correctOption -hint -authorSolution")
    .sort({ createdAt: -1 })
    .limit(100)
    .lean();
  const validPool = pool.filter(
    (q) => Array.isArray(q.options) && q.options.length >= 2
  );
  const selected = shuffleArray(validPool)
    .slice(0, count)
    .map((q) => {
      const { correctOption: _c, hint: _h, authorSolution: _s, ...publicQuestion } =
        q as Record<string, unknown>;
      return publicQuestion;
    });

  res.json({
    items: selected,
    totalAvailable: validPool.length,
    requested: count,
  });
});

// Public endpoint to grade a guest simulado without persisting to database
simuladosRouter.post(
  "/grade",
  apiWriteLimiter,
  async (req, res) => {
    const parsed = submitSimuladoAttemptSchema.safeParse(req.body);
    if (!parsed.success) {
      res.status(400).json({
        error: parsed.error.issues[0]?.message || "Dados do simulado inválidos.",
      });
      return;
    }

    const { scoredAnswers, review } = (await hasLiveDatabase())
      ? await scoreSimuladoSubmission(parsed.data)
      : scoreSeedSimuladoSubmission(parsed.data);

    if (scoredAnswers.length === 0) {
      res.status(400).json({
        error: "Nenhuma questão válida encontrada para corrigir o simulado.",
      });
      return;
    }

    const breakdown = computeSimuladoBreakdown(scoredAnswers);
    const completedAt = new Date().toISOString();

    res.json({
      attempt: {
        _id: `local-${Date.now()}`,
        title: sanitizeSimuladoTitle(parsed.data.title),
        olympiad: parsed.data.olympiad,
        level: sanitizeText(parsed.data.level || "").slice(0, 60),
        difficulty: parsed.data.difficulty || "todas",
        questionIds: scoredAnswers.map((a) => a.questionId),
        answers: scoredAnswers,
        totalQuestions: breakdown.totalQuestions,
        correctCount: breakdown.correctCount,
        accuracyPercent: breakdown.accuracyPercent,
        timerEnabled: Boolean(parsed.data.timerEnabled),
        timeLimitSeconds: parsed.data.timerEnabled
          ? parsed.data.timeLimitSeconds ?? null
          : null,
        elapsedSeconds: parsed.data.elapsedSeconds ?? 0,
        byTopic: breakdown.byTopic,
        byDifficulty: breakdown.byDifficulty,
        completedAt,
      },
      review,
    });
  }
);

// List authenticated user's simulado history
simuladosRouter.get(
  "/attempts",
  requireDatabase,
  requireAuth,
  async (req: AuthenticatedRequest, res) => {
    const items = await SimuladoAttempt.find({ userId: req.user!.sub })
      .sort({ completedAt: -1 })
      .limit(50)
      .lean();

    res.json({ items });
  }
);

// Submit a simulado attempt; scoring is computed authoritatively on the server
simuladosRouter.post(
  "/attempts",
  apiWriteLimiter,
  requireDatabase,
  requireAuth,
  async (req: AuthenticatedRequest, res) => {
    const parsed = submitSimuladoAttemptSchema.safeParse(req.body);
    if (!parsed.success) {
      res.status(400).json({
        error: parsed.error.issues[0]?.message || "Dados do simulado inválidos.",
      });
      return;
    }

    const { scoredAnswers, review } = await scoreSimuladoSubmission(parsed.data);

    if (scoredAnswers.length === 0) {
      res.status(400).json({
        error: "Nenhuma questão válida encontrada para registrar o simulado.",
      });
      return;
    }

    const breakdown = computeSimuladoBreakdown(scoredAnswers);
    const attempt = await SimuladoAttempt.create({
      userId: req.user!.sub,
      title: sanitizeSimuladoTitle(parsed.data.title),
      olympiad: parsed.data.olympiad,
      level: sanitizeText(parsed.data.level || "").slice(0, 60),
      difficulty: parsed.data.difficulty || "todas",
      questionIds: scoredAnswers.map((a) => a.questionId),
      answers: scoredAnswers,
      totalQuestions: breakdown.totalQuestions,
      correctCount: breakdown.correctCount,
      accuracyPercent: breakdown.accuracyPercent,
      timerEnabled: Boolean(parsed.data.timerEnabled),
      timeLimitSeconds: parsed.data.timerEnabled
        ? parsed.data.timeLimitSeconds ?? null
        : null,
      elapsedSeconds: parsed.data.elapsedSeconds ?? 0,
      byTopic: breakdown.byTopic,
      byDifficulty: breakdown.byDifficulty,
      completedAt: new Date(),
    });

    res.status(201).json({ attempt, review });
  }
);

// Delete own simulado attempt (scoped strictly to req.user.sub against IDOR)
simuladosRouter.delete(
  "/attempts/:id",
  apiWriteLimiter,
  requireDatabase,
  requireAuth,
  async (req: AuthenticatedRequest, res) => {
    const id = String(req.params.id);
    if (!mongoose.isValidObjectId(id)) {
      res.status(400).json({ error: "ID de tentativa inválido." });
      return;
    }

    const deleted = await SimuladoAttempt.findOneAndDelete({
      _id: id,
      userId: req.user!.sub,
    }).lean();

    if (!deleted) {
      res.status(404).json({ error: "Tentativa não encontrada." });
      return;
    }

    res.json({ ok: true });
  }
);
