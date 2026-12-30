import { Router } from "express";
import mongoose from "mongoose";
import { z } from "zod";
import {
  computeSeedExamFacets,
  findSeedExamQuestionById,
  getSeedExamQuestionsSummary,
  hasLiveDatabase,
  querySeedExamQuestions,
} from "../lib/seedCatalogFallback.js";
import {
  buildAccentInsensitiveRegex,
  parseQuestionNumberToken,
  parseYearToken,
  sanitizeSearchQuery,
  tokenizeSearchQuery,
} from "../lib/searchHelpers.js";
import { sanitizeText } from "../lib/security.js";
import {
  requireAuth,
  requireDatabase,
  requireRole,
} from "../middleware/auth.js";
import { apiWriteLimiter } from "../middleware/rateLimit.js";
import {
  ALL_EXAM_TOPICS,
  EXAM_AREAS,
  ExamQuestionTag,
  MATH_TOPICS,
  OBA_TOPICS,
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
  area: z.enum(EXAM_AREAS).default("matematica"),
  olympiad: z.enum(PAST_EXAM_OLYMPIADS),
  year: z.number().int().min(1979).max(2100),
  phase: z.string().trim().min(1).max(60).default("1ª Fase"),
  level: z.string().trim().min(1).max(60),
  questionNumber: z.number().int().min(1).max(100),
  title: z.string().trim().min(3).max(160),
  summary: z.string().trim().max(400).default(""),
  topic: z.enum(ALL_EXAM_TOPICS),
  subtopics: z.array(z.string().trim().min(1).max(80)).max(16).default([]),
  difficulty: z.enum(QUESTION_DIFFICULTIES).default("medio"),
  examPdfUrl: urlSchema,
  answerKeyUrl: urlSchema.or(z.literal("")).default(""),
  solutionUrl: urlSchema.or(z.literal("")).default(""),
  officialPortalUrl: urlSchema.or(z.literal("")).default(""),
  published: z.boolean().default(true),
});

const updateExamQuestionSchema = createExamQuestionSchema.partial();

type FacetField =
  | "area"
  | "olympiad"
  | "year"
  | "level"
  | "phase"
  | "topic"
  | "subtopic"
  | "difficulty";

interface ParsedExamQuestionFilters {
  area: string[];
  olympiad: string[];
  year: number[];
  level: string[];
  phase: string[];
  topic: string[];
  subtopic: string[];
  difficulty: string[];
  q: string;
}

interface FacetCountRow<T extends string | number = string> {
  _id: T;
  count: number;
}

interface RawFacetResult {
  areas: FacetCountRow<string>[];
  olympiads: FacetCountRow<string>[];
  years: FacetCountRow<number>[];
  levels: FacetCountRow<string>[];
  phases: FacetCountRow<string>[];
  topics: FacetCountRow<string>[];
  subtopics: FacetCountRow<string>[];
  difficulties: FacetCountRow<string>[];
  total: { count: number }[];
}

export interface FacetOption<T extends string | number = string> {
  value: T;
  count: number;
}

function parseQueryList(raw: unknown): string[] {
  const values: string[] = [];
  const rawItems = Array.isArray(raw) ? raw : typeof raw === "string" ? [raw] : [];
  for (const item of rawItems) {
    if (typeof item !== "string") continue;
    for (const part of item.split(",")) {
      const trimmed = part.trim();
      if (trimmed && !values.includes(trimmed)) {
        values.push(trimmed);
      }
    }
  }
  return values;
}

function parseAreaList(raw: unknown): { ok: true; areas: string[] } | { ok: false; error: string } {
  const rawValues = parseQueryList(raw).map((item) => item.toLowerCase());
  const areas: string[] = [];
  for (const item of rawValues) {
    if (item === "oba") {
      if (!areas.includes("astronomia")) areas.push("astronomia");
      if (!areas.includes("astronautica")) areas.push("astronautica");
      continue;
    }
    if (!(EXAM_AREAS as readonly string[]).includes(item)) {
      return { ok: false, error: "Área inválida." };
    }
    if (!areas.includes(item)) {
      areas.push(item);
    }
  }
  return { ok: true, areas };
}

function parseExamQuestionFilters(
  query: Record<string, unknown>
):
  | { ok: true; data: ParsedExamQuestionFilters }
  | { ok: false; error: string } {
  const parsedAreas = parseAreaList(query.area);
  if (!parsedAreas.ok) {
    return parsedAreas;
  }

  const rawTopics = parseQueryList(query.topic);
  for (const topic of rawTopics) {
    if (!(ALL_EXAM_TOPICS as readonly string[]).includes(topic)) {
      return { ok: false, error: "Conteúdo inválido." };
    }
  }

  const subtopics = parseQueryList(query.subtopic);

  const rawOlympiads = parseQueryList(query.olympiad).map((item) =>
    item.toLowerCase()
  );
  const olympiads: string[] = [];
  for (const olympiad of rawOlympiads) {
    if (!(PAST_EXAM_OLYMPIADS as readonly string[]).includes(olympiad)) {
      return { ok: false, error: "Olimpíada inválida." };
    }
    if (!olympiads.includes(olympiad)) {
      olympiads.push(olympiad);
    }
  }

  const levels = parseQueryList(query.level);
  const phases = parseQueryList(query.phase);

  const rawYears = parseQueryList(query.year);
  const years: number[] = [];
  for (const rawYear of rawYears) {
    const parsedYear = Number(rawYear);
    if (!Number.isInteger(parsedYear) || parsedYear < 1979 || parsedYear > 2100) {
      return { ok: false, error: "Ano inválido." };
    }
    if (!years.includes(parsedYear)) {
      years.push(parsedYear);
    }
  }

  const difficulties = parseQueryList(query.difficulty);
  for (const diff of difficulties) {
    if (!(QUESTION_DIFFICULTIES as readonly string[]).includes(diff)) {
      return { ok: false, error: "Dificuldade inválida." };
    }
  }

  const q = sanitizeSearchQuery(query.q);

  return {
    ok: true,
    data: {
      area: parsedAreas.areas,
      olympiad: olympiads,
      year: years,
      level: levels,
      phase: phases,
      topic: rawTopics,
      subtopic: subtopics,
      difficulty: difficulties,
      q,
    },
  };
}

function buildAreaMatchClause(areas: string[]): Record<string, unknown> | null {
  if (areas.length === 0) return null;
  const includesMath = areas.includes("matematica");
  if (includesMath && areas.length === 1) {
    return {
      $or: [{ area: "matematica" }, { area: { $exists: false } }],
    };
  }
  if (includesMath) {
    return {
      $or: [{ area: { $in: areas } }, { area: { $exists: false } }],
    };
  }
  return { area: areas.length === 1 ? areas[0] : { $in: areas } };
}

function buildMatchFilter(
  parsed: ParsedExamQuestionFilters,
  excludeField?: FacetField
): Record<string, unknown> {
  const clauses: Record<string, unknown>[] = [{ published: true }];

  if (excludeField !== "area") {
    const areaClause = buildAreaMatchClause(parsed.area);
    if (areaClause) clauses.push(areaClause);
  }

  const assign = <T extends string | number>(
    field: Exclude<FacetField, "area" | "subtopic">,
    values: T[]
  ) => {
    if (field === excludeField || values.length === 0) return;
    clauses.push({
      [field]: values.length === 1 ? values[0] : { $in: values },
    });
  };

  assign("olympiad", parsed.olympiad);
  assign("year", parsed.year);
  assign("level", parsed.level);
  assign("phase", parsed.phase);
  assign("topic", parsed.topic);
  assign("difficulty", parsed.difficulty);

  if (excludeField !== "subtopic" && parsed.subtopic.length > 0) {
    clauses.push({
      subtopics:
        parsed.subtopic.length === 1
          ? parsed.subtopic[0]
          : { $in: parsed.subtopic },
    });
  }

  if (parsed.q) {
    const tokens = tokenizeSearchQuery(parsed.q);
    for (const token of tokens) {
      const regex = buildAccentInsensitiveRegex(token);
      const tokenOr: Record<string, unknown>[] = [
        { title: regex },
        { summary: regex },
        { olympiad: regex },
        { level: regex },
        { phase: regex },
        { topic: regex },
        { subtopics: regex },
        { difficulty: regex },
      ];
      if (token === "media") {
        tokenOr.push({ difficulty: "medio" });
      }
      const qNum = parseQuestionNumberToken(token);
      if (qNum !== null) {
        tokenOr.push({ questionNumber: qNum });
      }
      const yearNum = parseYearToken(token);
      if (yearNum !== null) {
        tokenOr.push({ year: yearNum });
      }
      clauses.push({ $or: tokenOr });
    }
  }

  return clauses.length === 1 ? clauses[0] : { $and: clauses };
}

function mapFacetRows<T extends string | number>(
  rows: FacetCountRow<T>[] | undefined,
  compare: (a: FacetOption<T>, b: FacetOption<T>) => number
): FacetOption<T>[] {
  return (rows || [])
    .filter((row) => row._id !== null && row._id !== undefined)
    .map((row) => ({ value: row._id, count: row.count }))
    .sort(compare);
}

async function computeExamQuestionFacets(parsed: ParsedExamQuestionFilters) {
  const areaOrder = new Map<string, number>(
    EXAM_AREAS.map((area, index) => [area, index])
  );
  const topicOrder = new Map<string, number>(
    ALL_EXAM_TOPICS.map((topic, index) => [topic, index])
  );
  const difficultyOrder = new Map<string, number>(
    QUESTION_DIFFICULTIES.map((diff, index) => [diff, index])
  );

  const [raw] = await ExamQuestionTag.aggregate<RawFacetResult>([
    { $match: { published: true } },
    {
      $facet: {
        areas: [
          { $match: buildMatchFilter(parsed, "area") },
          {
            $group: {
              _id: { $ifNull: ["$area", "matematica"] },
              count: { $sum: 1 },
            },
          },
        ],
        olympiads: [
          { $match: buildMatchFilter(parsed, "olympiad") },
          { $group: { _id: "$olympiad", count: { $sum: 1 } } },
        ],
        years: [
          { $match: buildMatchFilter(parsed, "year") },
          { $group: { _id: "$year", count: { $sum: 1 } } },
        ],
        levels: [
          { $match: buildMatchFilter(parsed, "level") },
          { $group: { _id: "$level", count: { $sum: 1 } } },
        ],
        phases: [
          { $match: buildMatchFilter(parsed, "phase") },
          { $group: { _id: "$phase", count: { $sum: 1 } } },
        ],
        topics: [
          { $match: buildMatchFilter(parsed, "topic") },
          { $group: { _id: "$topic", count: { $sum: 1 } } },
        ],
        subtopics: [
          { $match: buildMatchFilter(parsed, "subtopic") },
          { $unwind: "$subtopics" },
          { $group: { _id: "$subtopics", count: { $sum: 1 } } },
        ],
        difficulties: [
          { $match: buildMatchFilter(parsed, "difficulty") },
          { $group: { _id: "$difficulty", count: { $sum: 1 } } },
        ],
        total: [
          { $match: buildMatchFilter(parsed) },
          { $count: "count" },
        ],
      },
    },
  ]);

  const facets = {
    areas: mapFacetRows(
      raw?.areas,
      (a, b) => (areaOrder.get(a.value) ?? 99) - (areaOrder.get(b.value) ?? 99)
    ),
    olympiads: mapFacetRows(raw?.olympiads, (a, b) =>
      a.value.localeCompare(b.value, "pt-BR")
    ),
    years: mapFacetRows(raw?.years, (a, b) => b.value - a.value),
    levels: mapFacetRows(raw?.levels, (a, b) =>
      a.value.localeCompare(b.value, "pt-BR", { numeric: true })
    ),
    phases: mapFacetRows(raw?.phases, (a, b) =>
      a.value.localeCompare(b.value, "pt-BR", { numeric: true })
    ),
    topics: mapFacetRows(
      raw?.topics,
      (a, b) => (topicOrder.get(a.value) ?? 99) - (topicOrder.get(b.value) ?? 99)
    ),
    subtopics: mapFacetRows(raw?.subtopics, (a, b) =>
      b.count !== a.count
        ? b.count - a.count
        : a.value.localeCompare(b.value, "pt-BR")
    ),
    difficulties: mapFacetRows(
      raw?.difficulties,
      (a, b) =>
        (difficultyOrder.get(a.value) ?? 99) -
        (difficultyOrder.get(b.value) ?? 99)
    ),
  };

  return {
    total: raw?.total?.[0]?.count ?? 0,
    facets,
    filters: {
      areas: facets.areas.map((opt) => opt.value),
      olympiads: facets.olympiads.map((opt) => opt.value),
      years: facets.years.map((opt) => opt.value),
      levels: facets.levels.map((opt) => opt.value),
      phases: facets.phases.map((opt) => opt.value),
      topics: facets.topics.map((opt) => opt.value),
      subtopics: facets.subtopics.map((opt) => opt.value),
      difficulties: facets.difficulties.map((opt) => opt.value),
    },
  };
}

examQuestionsRouter.get("/summary", async (req, res) => {
  const parsedAreas = parseAreaList(req.query.area);
  if (!parsedAreas.ok) {
    res.status(400).json({ error: parsedAreas.error });
    return;
  }

  const requestedAreas =
    parsedAreas.areas.length > 0 ? parsedAreas.areas : ["matematica"];

  if (!(await hasLiveDatabase())) {
    res.json(getSeedExamQuestionsSummary(requestedAreas));
    return;
  }
  const areaClause = buildAreaMatchClause(requestedAreas);
  const matchFilter: Record<string, unknown> = areaClause
    ? { $and: [{ published: true }, areaClause] }
    : { published: true };

  const rows = await ExamQuestionTag.aggregate<{ _id: string; count: number }>([
    { $match: matchFilter },
    { $group: { _id: "$topic", count: { $sum: 1 } } },
  ]);

  const seedTopics: readonly string[] =
    requestedAreas.length === 1 && requestedAreas[0] === "matematica"
      ? MATH_TOPICS
      : requestedAreas.every((a) => a === "astronomia" || a === "astronautica")
        ? OBA_TOPICS
        : ALL_EXAM_TOPICS;

  const counts: Record<string, number> = {};
  let total = 0;
  for (const topic of seedTopics) {
    counts[topic] = 0;
  }
  for (const row of rows) {
    counts[row._id] = row.count;
    total += row.count;
  }

  res.json({ counts, total });
});

examQuestionsRouter.get("/facets", async (req, res) => {
  const parsed = parseExamQuestionFilters(req.query as Record<string, unknown>);
  if (!parsed.ok) {
    res.status(400).json({ error: parsed.error });
    return;
  }

  if (!(await hasLiveDatabase())) {
    res.json(computeSeedExamFacets(parsed.data));
    return;
  }

  const facetData = await computeExamQuestionFacets(parsed.data);
  res.json(facetData);
});

examQuestionsRouter.get("/", async (req, res) => {
  const parsed = parseExamQuestionFilters(req.query as Record<string, unknown>);
  if (!parsed.ok) {
    res.status(400).json({ error: parsed.error });
    return;
  }

  const rawLimit = Number(req.query.limit);
  const limit =
    Number.isInteger(rawLimit) && rawLimit > 0 ? Math.min(rawLimit, 500) : 10;

  const rawSkip = Number(req.query.skip);
  const skip =
    Number.isInteger(rawSkip) && rawSkip >= 0 ? Math.min(rawSkip, 50000) : 0;

  if (!(await hasLiveDatabase())) {
    res.json(querySeedExamQuestions(parsed.data, limit, skip));
    return;
  }

  const filter = buildMatchFilter(parsed.data);

  const [items, facetData] = await Promise.all([
    ExamQuestionTag.find(filter)
      .sort({ year: -1, phase: 1, level: 1, questionNumber: 1 })
      .skip(skip)
      .limit(limit)
      .lean(),
    computeExamQuestionFacets(parsed.data),
  ]);

  res.json({
    items,
    total: facetData.total,
    returned: items.length,
    skip,
    limit,
    hasMore: skip + items.length < facetData.total,
    facets: facetData.facets,
    filters: facetData.filters,
  });
});

examQuestionsRouter.get("/:id", async (req, res) => {
  const id = String(req.params.id);
  if (!mongoose.isValidObjectId(id)) {
    res.status(400).json({ error: "ID inválido." });
    return;
  }

  if (!(await hasLiveDatabase())) {
    const seedItem = findSeedExamQuestionById(id);
    if (!seedItem) {
      res.status(404).json({ error: "Questão mapeada não encontrada." });
      return;
    }
    res.json(seedItem);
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
  apiWriteLimiter,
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

    const cleanTitle = sanitizeText(rest.title);
    const cleanPhase = sanitizeText(rest.phase);
    const cleanLevel = sanitizeText(rest.level);
    if (cleanTitle.length < 3 || !cleanPhase || !cleanLevel) {
      res.status(400).json({ error: "Título, fase e nível válidos são obrigatórios." });
      return;
    }

    try {
      const created = await ExamQuestionTag.create({
        ...rest,
        title: cleanTitle,
        summary: sanitizeText(rest.summary),
        phase: cleanPhase,
        level: cleanLevel,
        subtopics: rest.subtopics.map((s) => sanitizeText(s)).filter(Boolean),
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
  apiWriteLimiter,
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
    for (const field of ["title", "summary", "phase", "level"] as const) {
      if (typeof payload[field] === "string") {
        payload[field] = sanitizeText(payload[field] as string);
      }
    }
    if (typeof payload.title === "string" && payload.title.length < 3) {
      res.status(400).json({ error: "Título inválido após sanitização." });
      return;
    }
    if (typeof payload.phase === "string" && payload.phase.length < 1) {
      res.status(400).json({ error: "Fase inválida após sanitização." });
      return;
    }
    if (typeof payload.level === "string" && payload.level.length < 1) {
      res.status(400).json({ error: "Nível inválido após sanitização." });
      return;
    }
    if (Array.isArray(payload.subtopics)) {
      payload.subtopics = (payload.subtopics as string[])
        .map((s) => sanitizeText(s))
        .filter(Boolean);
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
  apiWriteLimiter,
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
