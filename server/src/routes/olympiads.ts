import { Router } from "express";
import { OLYMPIADS } from "../data/olympiads.js";
import { requireDatabase } from "../middleware/auth.js";
import { PAST_EXAM_OLYMPIADS, PastExam, type PastExamOlympiad } from "../models/PastExam.js";

export const olympiadsRouter = Router();

function isValidPastExamSlug(slug: string): slug is PastExamOlympiad {
  return (PAST_EXAM_OLYMPIADS as readonly string[]).includes(slug);
}

olympiadsRouter.get("/", (_req, res) => {
  res.json({ items: OLYMPIADS });
});

olympiadsRouter.get("/:slug/exams", requireDatabase, async (req, res) => {
  const slug = String(req.params.slug).trim().toLowerCase();
  if (!isValidPastExamSlug(slug)) {
    res.status(404).json({ error: "Olimpíada não encontrada." });
    return;
  }

  const baseFilter = { olympiad: slug, published: true };
  const filter: Record<string, unknown> = { ...baseFilter };

  if (typeof req.query.year === "string" && req.query.year.trim()) {
    const parsedYear = Number(req.query.year.trim());
    if (!Number.isInteger(parsedYear) || parsedYear < 1979 || parsedYear > 2100) {
      res.status(400).json({ error: "Ano inválido." });
      return;
    }
    filter.year = parsedYear;
  }

  if (typeof req.query.level === "string" && req.query.level.trim()) {
    filter.level = req.query.level.trim();
  }

  if (typeof req.query.phase === "string" && req.query.phase.trim()) {
    filter.phase = req.query.phase.trim();
  }

  const [items, years, levels, phases] = await Promise.all([
    PastExam.find(filter)
      .sort({ year: -1, phase: 1, level: 1, variant: 1 })
      .lean(),
    PastExam.distinct("year", baseFilter),
    PastExam.distinct("level", baseFilter),
    PastExam.distinct("phase", baseFilter),
  ]);

  const sortedYears = (years as number[]).sort((a, b) => b - a);
  const sortedLevels = (levels as string[]).sort((a, b) =>
    a.localeCompare(b, "pt-BR", { numeric: true })
  );
  const sortedPhases = (phases as string[]).sort((a, b) =>
    a.localeCompare(b, "pt-BR", { numeric: true })
  );

  res.json({
    olympiad: slug,
    items,
    total: items.length,
    filters: {
      years: sortedYears,
      levels: sortedLevels,
      phases: sortedPhases,
    },
  });
});

olympiadsRouter.get("/:slug", (req, res) => {
  const olympiad = OLYMPIADS.find((item) => item.slug === req.params.slug);
  if (!olympiad) {
    res.status(404).json({ error: "Olimpíada não encontrada." });
    return;
  }
  res.json(olympiad);
});
