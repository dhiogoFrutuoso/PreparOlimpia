import { Router } from "express";
import mongoose from "mongoose";
import {
  buildAccentInsensitiveRegex,
  sanitizeSearchQuery,
  tokenizeSearchQuery,
} from "../lib/searchHelpers.js";
import { sanitizeText } from "../lib/security.js";
import {
  findSeedVideoById,
  hasLiveDatabase,
  querySeedVideos,
} from "../lib/seedCatalogFallback.js";
import { getDurationFilterClause } from "../lib/videoSchemas.js";
import {
  VIDEO_AREAS,
  VIDEO_DIFFICULTIES,
  VIDEO_DURATION_BUCKETS,
  VIDEO_FORMATS,
  VIDEO_OLYMPIADS,
  VIDEO_PLATFORMS,
  VideoLesson,
} from "../models/VideoLesson.js";

export const videosRouter = Router();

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

// Public listing of curated free external video lessons & courses (no video hosting)
videosRouter.get("/", async (req, res) => {
  const filter: Record<string, unknown> = { published: true };

  let topicParam: string | undefined;
  let areaParam: string | undefined;
  let olympiadParam: string | undefined;
  let difficultyParam: string | undefined;
  let platformParam: string | undefined;
  let formatParam: string | undefined;
  let durationParam: (typeof VIDEO_DURATION_BUCKETS)[number] | undefined;
  const searchQuery = sanitizeSearchQuery(req.query.q);

  if (typeof req.query.topic === "string" && req.query.topic.trim()) {
    topicParam = sanitizeText(req.query.topic).slice(0, 80);
    filter.topic = topicParam;
  }

  if (typeof req.query.area === "string" && req.query.area.trim()) {
    const area = req.query.area.trim().toLowerCase();
    if (!(VIDEO_AREAS as readonly string[]).includes(area)) {
      res.status(400).json({ error: "Área inválida." });
      return;
    }
    areaParam = area;
    filter.area = area;
  }

  if (typeof req.query.olympiad === "string" && req.query.olympiad.trim()) {
    const olympiad = req.query.olympiad.trim().toLowerCase();
    if (!(VIDEO_OLYMPIADS as readonly string[]).includes(olympiad)) {
      res.status(400).json({ error: "Olimpíada inválida." });
      return;
    }
    olympiadParam = olympiad;
    filter.olympiads = olympiad;
  }

  if (typeof req.query.difficulty === "string" && req.query.difficulty.trim()) {
    const difficulty = req.query.difficulty.trim().toLowerCase();
    if (!(VIDEO_DIFFICULTIES as readonly string[]).includes(difficulty)) {
      res.status(400).json({ error: "Dificuldade inválida." });
      return;
    }
    difficultyParam = difficulty;
    filter.difficulty = difficulty;
  }

  if (typeof req.query.platform === "string" && req.query.platform.trim()) {
    const platform = req.query.platform.trim().toLowerCase();
    if (!(VIDEO_PLATFORMS as readonly string[]).includes(platform)) {
      res.status(400).json({ error: "Plataforma inválida." });
      return;
    }
    platformParam = platform;
    filter.platform = platform;
  }

  if (typeof req.query.format === "string" && req.query.format.trim()) {
    const format = req.query.format.trim().toLowerCase();
    if (!(VIDEO_FORMATS as readonly string[]).includes(format)) {
      res.status(400).json({ error: "Formato inválido." });
      return;
    }
    formatParam = format;
    filter.format = format;
  }

  if (typeof req.query.duration === "string" && req.query.duration.trim()) {
    const duration = req.query.duration.trim().toLowerCase();
    if (!(VIDEO_DURATION_BUCKETS as readonly string[]).includes(duration)) {
      res.status(400).json({ error: "Filtro de duração inválido." });
      return;
    }
    durationParam = duration as (typeof VIDEO_DURATION_BUCKETS)[number];
    filter.durationMinutes = getDurationFilterClause(durationParam);
  }

  if (searchQuery) {
    const tokens = tokenizeSearchQuery(searchQuery);
    const andClauses: Record<string, unknown>[] = [];
    for (const token of tokens) {
      const regex = buildAccentInsensitiveRegex(token);
      const tokenOr: Record<string, unknown>[] = [
        { title: regex },
        { description: regex },
        { author: regex },
        { topic: regex },
        { platform: regex },
        { format: regex },
        { area: regex },
        { olympiads: regex },
        { difficulty: regex },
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

  const page = parsePositiveInt(req.query.page, 1, 1, 1000);
  if (page === null) {
    res.status(400).json({ error: "Parâmetro de página inválido." });
    return;
  }

  const limit = parsePositiveInt(req.query.limit, 24, 1, 60);
  if (limit === null) {
    res.status(400).json({ error: "Parâmetro de limite inválido." });
    return;
  }

  if (!(await hasLiveDatabase())) {
    res.json(
      querySeedVideos({
        topic: topicParam,
        area: areaParam,
        olympiad: olympiadParam,
        difficulty: difficultyParam,
        platform: platformParam,
        format: formatParam,
        duration: durationParam,
        q: searchQuery || undefined,
        page,
        limit,
      })
    );
    return;
  }

  const skip = (page - 1) * limit;
  const publishedFilter = { published: true };

  const [items, total, topics, platforms, formats, difficulties, areas, olympiads] =
    await Promise.all([
      VideoLesson.find(filter)
        .sort({ area: 1, topic: 1, difficulty: 1, durationMinutes: 1 })
        .skip(skip)
        .limit(limit)
        .lean(),
      VideoLesson.countDocuments(filter),
      VideoLesson.distinct("topic", publishedFilter),
      VideoLesson.distinct("platform", publishedFilter),
      VideoLesson.distinct("format", publishedFilter),
      VideoLesson.distinct("difficulty", publishedFilter),
      VideoLesson.distinct("area", publishedFilter),
      VideoLesson.distinct("olympiads", publishedFilter),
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
      topics: sortPt(topics),
      platforms: VIDEO_PLATFORMS.filter((p) => (platforms as unknown[]).includes(p)),
      formats: VIDEO_FORMATS.filter((f) => (formats as unknown[]).includes(f)),
      difficulties: VIDEO_DIFFICULTIES.filter((d) =>
        (difficulties as unknown[]).includes(d)
      ),
      areas: VIDEO_AREAS.filter((a) => (areas as unknown[]).includes(a)),
      olympiads: sortPt(olympiads),
    },
  });
});

videosRouter.get("/:id", async (req, res) => {
  const id = String(req.params.id);
  if (!mongoose.isValidObjectId(id)) {
    res.status(400).json({ error: "ID de videoaula inválido." });
    return;
  }

  if (!(await hasLiveDatabase())) {
    const seedVideo = findSeedVideoById(id);
    if (!seedVideo) {
      res.status(404).json({ error: "Videoaula não encontrada." });
      return;
    }
    res.json(seedVideo);
    return;
  }

  const video = await VideoLesson.findOne({ _id: id, published: true }).lean();
  if (!video) {
    res.status(404).json({ error: "Videoaula não encontrada." });
    return;
  }

  res.json(video);
});
