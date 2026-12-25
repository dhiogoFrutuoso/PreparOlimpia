import { Router } from "express";
import mongoose from "mongoose";
import { z } from "zod";
import {
  requireAuth,
  requireDatabase,
  requireRole,
} from "../middleware/auth.js";
import {
  ExamQuestionTag,
  MATH_TOPICS,
  QUESTION_DIFFICULTIES,
} from "../models/ExamQuestionTag.js";
import { PAST_EXAM_OLYMPIADS } from "../models/PastExam.js";

export const examQuestionsRouter = Router();

const urlSchema = z.string().trim().url().refine(
  (value) => value.startsWith("https://") || value.startsWith("http://"),
  { message: "URL deve usar http:// ou https://." }
);

const createExamQuestionSchema = z.object({
  pastExamId: z.string().trim().optional().nullable(),
  olympiad: z.enum(PAST_EXAM_OLYMPIADS),
  year: z.number().int().min(1979).max(2100),
  phase: z.string().trim().min(1).max(60).default("1ª Fase"),
  level: z.string().trim().min(1).max(60),
  questionNumber: z.number().int().min(1).max(100),
  title: z.string().trim().min(3).max(160),
  summary: z.string().trim().max(400).default(""),
  topic: z.enum(MATH_TOPICS),
  subtopics: z.array(z.string().trim().min(1).max(60)).max(12).default([]),
  difficulty: z.enum(QUESTION_DIFFICULTIES).default("medio"),
  examPdfUrl: urlSchema,
  answerKeyUrl: urlSchema.or(z.literal("")).default(""),
  solutionUrl: urlSchema.or(z.literal("")).default(""),
  officialPortalUrl: urlSchema.or(z.literal("")).default(""),
  published: z.boolean().default(true),
});

const updateExamQuestionSchema = createExamQuestionSchema.partial();

examQuestionsRouter.get("/summary", requireDatabase, async (_req, res) => {
  const rows = await ExamQuestionTag.aggregate<{ _id: string; count: number }>([
    { $match: { published: true } },
    { $group: { _id: "$topic", count: { $sum: 1 } } },
  ]);

  const counts: Record<string, number> = {};
  let total = 0;
  for (const topic of MATH_TOPICS) {
    counts[topic] = 0;
  }
  for (const row of rows) {
    counts[row._id] = row.count;
    total += row.count;
  }

  res.json({ counts, total });
});

examQuestionsRouter.get("/", requireDatabase, async (req, res) => {
  const facetBase: Record<string, unknown> = { published: true };

  if (typeof req.query.topic === "string" && req.query.topic.trim()) {
    const topic = req.query.topic.trim();
    if (!(MATH_TOPICS as readonly string[]).includes(topic)) {
      res.status(400).json({ error: "Conteúdo inválido." });
      return;
    }
    facetBase.topic = topic;
  }

  const filter: Record<string, unknown> = { ...facetBase };

  if (typeof req.query.olympiad === "string" && req.query.olympiad.trim()) {
    const olympiad = req.query.olympiad.trim().toLowerCase();
    if (!(PAST_EXAM_OLYMPIADS as readonly string[]).includes(olympiad)) {
      res.status(400).json({ error: "Olimpíada inválida." });
      return;
    }
    filter.olympiad = olympiad;
  }

  if (typeof req.query.level === "string" && req.query.level.trim()) {
    filter.level = req.query.level.trim();
  }

  if (typeof req.query.phase === "string" && req.query.phase.trim()) {
    filter.phase = req.query.phase.trim();
  }

  if (typeof req.query.year === "string" && req.query.year.trim()) {
    const parsedYear = Number(req.query.year.trim());
    if (!Number.isInteger(parsedYear) || parsedYear < 1979 || parsedYear > 2100) {
      res.status(400).json({ error: "Ano inválido." });
      return;
    }
    filter.year = parsedYear;
  }

  if (typeof req.query.difficulty === "string" && req.query.difficulty.trim()) {
    const diff = req.query.difficulty.trim();
    if (!(QUESTION_DIFFICULTIES as readonly string[]).includes(diff)) {
      res.status(400).json({ error: "Dificuldade inválida." });
      return;
    }
    filter.difficulty = diff;
  }

  const [items, years, levels, olympiads] = await Promise.all([
    ExamQuestionTag.find(filter)
      .sort({ year: -1, phase: 1, level: 1, questionNumber: 1 })
      .limit(200)
      .lean(),
    ExamQuestionTag.distinct("year", facetBase),
    ExamQuestionTag.distinct("level", facetBase),
    ExamQuestionTag.distinct("olympiad", facetBase),
  ]);

  res.json({
    items,
    total: items.length,
    filters: {
      years: (years as number[]).sort((a, b) => b - a),
      levels: (levels as string[]).sort((a, b) =>
        a.localeCompare(b, "pt-BR", { numeric: true })
      ),
      olympiads: (olympiads as string[]).sort((a, b) => a.localeCompare(b, "pt-BR")),
    },
  });
});

examQuestionsRouter.get("/:id", requireDatabase, async (req, res) => {
  const id = String(req.params.id);
  if (!mongoose.isValidObjectId(id)) {
    res.status(400).json({ error: "ID inválido." });
    return;
  }

  const item = await ExamQuestionTag.findOne({ _id: id, published: true }).lean();
  if (!item) {
    res.status(404).json({ error: "Questão mapeada não encontrada." });
    return;
  }

  res.json(item);
});

examQuestionsRouter.post(
  "/",
  requireDatabase,
  requireAuth,
  requireRole("admin"),
  async (req, res) => {
    const parsed = createExamQuestionSchema.safeParse(req.body);
    if (!parsed.success) {
      res.status(400).json({
        error: parsed.error.issues[0]?.message || "Dados inválidos.",
      });
      return;
    }

    const { pastExamId, ...rest } = parsed.data;
    if (pastExamId && !mongoose.isValidObjectId(pastExamId)) {
      res.status(400).json({ error: "pastExamId inválido." });
      return;
    }

    try {
      const created = await ExamQuestionTag.create({
        ...rest,
        pastExamId: pastExamId || null,
      });
      res.status(201).json(created);
    } catch (error) {
      const message =
        error instanceof Error && "code" in error && (error as { code?: number }).code === 11000
          ? "Essa questão já está mapeada (mesma olimpíada, ano, fase, nível e número)."
          : "Não foi possível salvar o mapeamento da questão.";
      res.status(409).json({ error: message });
    }
  }
);

examQuestionsRouter.patch(
  "/:id",
  requireDatabase,
  requireAuth,
  requireRole("admin"),
  async (req, res) => {
    const id = String(req.params.id);
    if (!mongoose.isValidObjectId(id)) {
      res.status(400).json({ error: "ID inválido." });
      return;
    }

    const parsed = updateExamQuestionSchema.safeParse(req.body);
    if (!parsed.success) {
      res.status(400).json({
        error: parsed.error.issues[0]?.message || "Dados inválidos.",
      });
      return;
    }

    const payload: Record<string, unknown> = { ...parsed.data };
    if ("pastExamId" in payload) {
      const pid = payload.pastExamId as string | null | undefined;
      if (pid && !mongoose.isValidObjectId(pid)) {
        res.status(400).json({ error: "pastExamId inválido." });
        return;
      }
      payload.pastExamId = pid || null;
    }

    const updated = await ExamQuestionTag.findByIdAndUpdate(id, payload, {
      new: true,
    }).lean();

    if (!updated) {
      res.status(404).json({ error: "Questão mapeada não encontrada." });
      return;
    }

    res.json(updated);
  }
);

examQuestionsRouter.delete(
  "/:id",
  requireDatabase,
  requireAuth,
  requireRole("admin"),
  async (req, res) => {
    const id = String(req.params.id);
    if (!mongoose.isValidObjectId(id)) {
      res.status(400).json({ error: "ID inválido." });
      return;
    }

    const deleted = await ExamQuestionTag.findByIdAndDelete(id).lean();
    if (!deleted) {
      res.status(404).json({ error: "Questão mapeada não encontrada." });
      return;
    }

    res.status(204).send();
  }
);
