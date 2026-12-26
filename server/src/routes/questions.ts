import { Router } from "express";
import mongoose from "mongoose";
import { z } from "zod";
import { sanitizeText } from "../lib/security.js";
import {
  requireAuth,
  requireDatabase,
  requireRole,
  type AuthenticatedRequest,
} from "../middleware/auth.js";
import { apiWriteLimiter } from "../middleware/rateLimit.js";
import { Question } from "../models/Question.js";

export const questionsRouter = Router();

const OLYMPIAD_FILTER_VALUES = ["mandacaru", "canguru", "obmep", "obm", "geral"] as const;
const DIFFICULTY_FILTER_VALUES = ["facil", "medio", "dificil"] as const;

const createQuestionSchema = z.object({
  title: z.string().trim().min(3).max(140),
  statement: z.string().trim().min(10).max(10000),
  olympiad: z.enum(OLYMPIAD_FILTER_VALUES),
  level: z.string().trim().min(1).max(60),
  topic: z.string().trim().min(2).max(80),
  difficulty: z.enum(DIFFICULTY_FILTER_VALUES).default("medio"),
  type: z.enum(["multipla_escolha", "dissertativa"]).default("multipla_escolha"),
  options: z
    .array(
      z.object({
        label: z.string().trim().min(1).max(4),
        text: z.string().trim().min(1).max(1000),
      })
    )
    .max(10)
    .default([]),
  correctOption: z.string().trim().max(4).optional(),
  hint: z.string().trim().max(2000).default(""),
  authorSolution: z.string().trim().max(15000).default(""),
  isOriginal: z.boolean().default(true),
  sourceNote: z.string().trim().max(240).optional(),
  published: z.boolean().default(false),
});

const updateQuestionSchema = createQuestionSchema.partial();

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

// Public listing of published original questions with filters and pagination
questionsRouter.get("/", requireDatabase, async (req, res) => {
  const filter: Record<string, unknown> = { published: true };

  if (typeof req.query.olympiad === "string" && req.query.olympiad.trim()) {
    const olympiad = req.query.olympiad.trim().toLowerCase();
    if (!(OLYMPIAD_FILTER_VALUES as readonly string[]).includes(olympiad)) {
      res.status(400).json({ error: "Olimpíada inválida." });
      return;
    }
    filter.olympiad = olympiad;
  }
  if (typeof req.query.level === "string" && req.query.level.trim()) {
    filter.level = sanitizeText(req.query.level).slice(0, 60);
  }
  if (typeof req.query.topic === "string" && req.query.topic.trim()) {
    filter.topic = sanitizeText(req.query.topic).slice(0, 80);
  }
  if (typeof req.query.difficulty === "string" && req.query.difficulty.trim()) {
    const difficulty = req.query.difficulty.trim().toLowerCase();
    if (!(DIFFICULTY_FILTER_VALUES as readonly string[]).includes(difficulty)) {
      res.status(400).json({ error: "Dificuldade inválida." });
      return;
    }
    filter.difficulty = difficulty;
  }

  const page = parsePositiveInt(req.query.page, 1, 1, 10000);
  if (page === null) {
    res.status(400).json({ error: "Parâmetro de página inválido." });
    return;
  }

  const limit = parsePositiveInt(req.query.limit, 10, 1, 50);
  if (limit === null) {
    res.status(400).json({ error: "Parâmetro de limite inválido." });
    return;
  }

  const skip = (page - 1) * limit;
  const publishedFilter = { published: true };

  const [items, total, olympiads, topics, levels, difficulties] = await Promise.all([
    Question.find(filter)
      .sort({ createdAt: -1 })
      .skip(skip)
      .limit(limit)
      .lean(),
    Question.countDocuments(filter),
    Question.distinct("olympiad", publishedFilter),
    Question.distinct("topic", publishedFilter),
    Question.distinct("level", publishedFilter),
    Question.distinct("difficulty", publishedFilter),
  ]);

  const totalPages = Math.max(1, Math.ceil(total / limit));
  const sortPt = (list: unknown[]) =>
    list
      .filter((v): v is string => typeof v === "string" && v.trim().length > 0)
      .sort((a, b) => a.localeCompare(b, "pt-BR", { numeric: true }));

  res.json({
    items,
    total,
    page,
    limit,
    totalPages,
    filters: {
      olympiads: sortPt(olympiads),
      topics: sortPt(topics),
      levels: sortPt(levels),
      difficulties: DIFFICULTY_FILTER_VALUES.filter((d) =>
        (difficulties as unknown[]).includes(d)
      ),
    },
  });
});

questionsRouter.get("/:id", requireDatabase, async (req, res) => {
  const id = String(req.params.id);
  if (!mongoose.isValidObjectId(id)) {
    res.status(400).json({ error: "ID de questão inválido." });
    return;
  }

  const question = await Question.findOne({ _id: id, published: true }).lean();
  if (!question) {
    res.status(404).json({ error: "Questão não encontrada." });
    return;
  }

  res.json(question);
});

// Admin-only routes for authoring the future original question bank
questionsRouter.post(
  "/",
  apiWriteLimiter,
  requireDatabase,
  requireAuth,
  requireRole("admin"),
  async (req: AuthenticatedRequest, res) => {
    const parsed = createQuestionSchema.safeParse(req.body);
    if (!parsed.success) {
      res.status(400).json({
        error: parsed.error.issues[0]?.message || "Dados da questão inválidos.",
      });
      return;
    }

    const question = await Question.create({
      ...parsed.data,
      createdBy: req.user!.sub,
    });

    res.status(201).json(question);
  }
);

questionsRouter.patch(
  "/:id",
  apiWriteLimiter,
  requireDatabase,
  requireAuth,
  requireRole("admin"),
  async (req, res) => {
    const id = String(req.params.id);
    if (!mongoose.isValidObjectId(id)) {
      res.status(400).json({ error: "ID de questão inválido." });
      return;
    }

    const parsed = updateQuestionSchema.safeParse(req.body);
    if (!parsed.success) {
      res.status(400).json({
        error: parsed.error.issues[0]?.message || "Dados inválidos.",
      });
      return;
    }

    const updated = await Question.findByIdAndUpdate(id, parsed.data, {
      new: true,
    }).lean();

    if (!updated) {
      res.status(404).json({ error: "Questão não encontrada." });
      return;
    }

    res.json(updated);
  }
);

questionsRouter.delete(
  "/:id",
  apiWriteLimiter,
  requireDatabase,
  requireAuth,
  requireRole("admin"),
  async (req, res) => {
    const id = String(req.params.id);
    if (!mongoose.isValidObjectId(id)) {
      res.status(400).json({ error: "ID de questão inválido." });
      return;
    }

    const deleted = await Question.findByIdAndDelete(id).lean();
    if (!deleted) {
      res.status(404).json({ error: "Questão não encontrada." });
      return;
    }

    res.status(204).send();
  }
);
