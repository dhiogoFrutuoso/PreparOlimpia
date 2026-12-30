import { Router } from "express";
import mongoose from "mongoose";
import {
  createQuestionSchema,
  QUESTION_DIFFICULTY_VALUES,
  QUESTION_OLYMPIAD_VALUES,
  sanitizeQuestionPayload,
  updateQuestionSchema,
} from "../lib/questionSchemas.js";
import {
  buildAccentInsensitiveRegex,
  sanitizeSearchQuery,
  tokenizeSearchQuery,
} from "../lib/searchHelpers.js";
import { sanitizeText } from "../lib/security.js";
import {
  findSeedQuestionById,
  hasLiveDatabase,
  querySeedQuestions,
} from "../lib/seedCatalogFallback.js";
import {
  requireAuth,
  requireDatabase,
  requireRole,
  type AuthenticatedRequest,
} from "../middleware/auth.js";
import { apiWriteLimiter } from "../middleware/rateLimit.js";
import { Question } from "../models/Question.js";

export const questionsRouter = Router();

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

// Public listing of published, non-deleted original questions with filters and pagination
questionsRouter.get("/", async (req, res) => {
  const filter: Record<string, unknown> = {
    published: true,
    isOriginal: { $ne: false },
    ...NOT_DELETED_CLAUSE,
  };

  let olympiadParam: string | undefined;
  let levelParam: string | undefined;
  let topicParam: string | undefined;
  let subtopicParam: string | undefined;
  let competencyParam: string | undefined;
  let difficultyParam: string | undefined;
  const searchQuery = sanitizeSearchQuery(req.query.q);

  if (typeof req.query.olympiad === "string" && req.query.olympiad.trim()) {
    const olympiad = req.query.olympiad.trim().toLowerCase();
    if (!(QUESTION_OLYMPIAD_VALUES as readonly string[]).includes(olympiad)) {
      res.status(400).json({ error: "Olimpíada inválida." });
      return;
    }
    filter.olympiad = olympiad;
    olympiadParam = olympiad;
  }
  if (typeof req.query.level === "string" && req.query.level.trim()) {
    levelParam = sanitizeText(req.query.level).slice(0, 60);
    filter.level = levelParam;
  }
  if (typeof req.query.topic === "string" && req.query.topic.trim()) {
    topicParam = sanitizeText(req.query.topic).slice(0, 80);
    filter.topic = topicParam;
  }
  if (typeof req.query.subtopic === "string" && req.query.subtopic.trim()) {
    subtopicParam = sanitizeText(req.query.subtopic).toLowerCase().slice(0, 80);
    filter.subtopic = subtopicParam;
  }
  if (typeof req.query.competency === "string" && req.query.competency.trim()) {
    competencyParam = sanitizeText(req.query.competency).toUpperCase().slice(0, 20);
    filter.competency = competencyParam;
  }
  if (typeof req.query.difficulty === "string" && req.query.difficulty.trim()) {
    const difficulty = req.query.difficulty.trim().toLowerCase();
    if (!(QUESTION_DIFFICULTY_VALUES as readonly string[]).includes(difficulty)) {
      res.status(400).json({ error: "Dificuldade inválida." });
      return;
    }
    filter.difficulty = difficulty;
    difficultyParam = difficulty;
  }

  if (searchQuery) {
    const tokens = tokenizeSearchQuery(searchQuery);
    const andClauses: Record<string, unknown>[] = [];
    for (const token of tokens) {
      const regex = buildAccentInsensitiveRegex(token);
      const tokenOr: Record<string, unknown>[] = [
        { title: regex },
        { statement: regex },
        { olympiad: regex },
        { level: regex },
        { topic: regex },
        { subtopic: regex },
        { competency: regex },
        { difficulty: regex },
        { sourceNote: regex },
      ];
      if (token === "media") {
        tokenOr.push({ difficulty: "medio" });
      }
      andClauses.push({ $or: tokenOr });
    }
    if (andClauses.length > 0) {
      filter.$and = andClauses;
    }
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

  if (!(await hasLiveDatabase())) {
    res.json(
      querySeedQuestions({
        olympiad: olympiadParam,
        level: levelParam,
        topic: topicParam,
        subtopic: subtopicParam,
        competency: competencyParam,
        difficulty: difficultyParam,
        q: searchQuery || undefined,
        page,
        limit,
      })
    );
    return;
  }

  const skip = (page - 1) * limit;
  const publishedFilter = {
    published: true,
    isOriginal: { $ne: false },
    ...NOT_DELETED_CLAUSE,
  };

  const [items, total, olympiads, topics, subtopics, competencies, levels, difficulties] =
    await Promise.all([
      Question.find(filter)
        .sort({ createdAt: -1 })
        .skip(skip)
        .limit(limit)
        .lean(),
      Question.countDocuments(filter),
      Question.distinct("olympiad", publishedFilter),
      Question.distinct("topic", publishedFilter),
      Question.distinct("subtopic", publishedFilter),
      Question.distinct("competency", publishedFilter),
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
    hasMore: skip + items.length < total,
    filters: {
      olympiads: sortPt(olympiads),
      topics: sortPt(topics),
      subtopics: sortPt(subtopics),
      competencies: sortPt(competencies),
      levels: sortPt(levels),
      difficulties: QUESTION_DIFFICULTY_VALUES.filter((d) =>
        (difficulties as unknown[]).includes(d)
      ),
    },
  });
});

questionsRouter.get("/:id", async (req, res) => {
  const id = String(req.params.id);
  if (!mongoose.isValidObjectId(id)) {
    res.status(400).json({ error: "ID de questão inválido." });
    return;
  }

  if (!(await hasLiveDatabase())) {
    const seedQuestion = findSeedQuestionById(id);
    if (!seedQuestion) {
      res.status(404).json({ error: "Questão não encontrada." });
      return;
    }
    res.json(seedQuestion);
    return;
  }

  const question = await Question.findOne({
    _id: id,
    published: true,
    isOriginal: { $ne: false },
    ...NOT_DELETED_CLAUSE,
  }).lean();
  if (!question) {
    res.status(404).json({ error: "Questão não encontrada." });
    return;
  }

  res.json(question);
});

// Admin-only routes for authoring the original question bank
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

    const sanitized = sanitizeQuestionPayload(parsed.data);
    const question = await Question.create({
      ...sanitized,
      deletedAt: null,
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

    const { restore, ...rest } = parsed.data;
    const sanitized = sanitizeQuestionPayload(rest);
    if (restore) {
      sanitized.deletedAt = null;
    }

    const updated = await Question.findByIdAndUpdate(id, sanitized, {
      new: true,
    }).lean();

    if (!updated) {
      res.status(404).json({ error: "Questão não encontrada." });
      return;
    }

    res.json(updated);
  }
);

// Soft delete: preserva o registro no banco como arquivado (deletedAt) e despublica.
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

    const archived = await Question.findByIdAndUpdate(
      id,
      { $set: { published: false, deletedAt: new Date() } },
      { new: true }
    ).lean();
    if (!archived) {
      res.status(404).json({ error: "Questão não encontrada." });
      return;
    }

    res.json({ ok: true, item: archived });
  }
);
