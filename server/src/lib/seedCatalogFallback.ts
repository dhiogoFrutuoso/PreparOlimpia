import { connectDatabase, isDatabaseConnected } from "../config/db.js";
import { AUTHOR_QUESTIONS_SEED } from "../data/authorQuestionsSeed.js";
import {
  EXAM_QUESTION_TAGS_SEED,
  PAST_EXAMS_SEED,
} from "../data/pastExamsSeed.js";
import { VIDEO_LESSONS_SEED } from "../data/videoLessonsSeed.js";
import {
  QUESTION_DIFFICULTY_VALUES,
} from "./questionSchemas.js";
import {
  matchesAllSearchTokens,
  normalizeSearchText,
  parseQuestionNumberToken,
  tokenizeSearchQuery,
} from "./searchHelpers.js";
import { type ScoredAnswerEntry } from "./simuladoSchemas.js";
import {
  ALL_EXAM_TOPICS,
  EXAM_AREAS,
  MATH_TOPICS,
  OBA_TOPICS,
  QUESTION_DIFFICULTIES,
} from "../models/ExamQuestionTag.js";
import {
  VIDEO_AREAS,
  VIDEO_DIFFICULTIES,
  VIDEO_FORMATS,
  VIDEO_PLATFORMS,
} from "../models/VideoLesson.js";

function makeSeedObjectId(prefixHex: string, index: number): string {
  return `${prefixHex}${String(index + 1).padStart(24 - prefixHex.length, "0")}`;
}

export async function hasLiveDatabase(): Promise<boolean> {
  if (isDatabaseConnected()) return true;
  return connectDatabase();
}

const SEED_QUESTIONS = AUTHOR_QUESTIONS_SEED.map((q, index) => ({
  _id: makeSeedObjectId("100000000000000000", index),
  ...q,
  subtopic: q.subtopic ?? "",
  competency: q.competency ?? "",
  hint: q.hint ?? "",
  authorSolution: q.authorSolution ?? "",
  correctOption: q.correctOption ?? "",
  figure: q.figure ?? null,
  deletedAt: null as Date | null,
}));

const SEED_VIDEOS = VIDEO_LESSONS_SEED.map((v, index) => ({
  _id: makeSeedObjectId("200000000000000000", index),
  ...v,
  authorUrl: v.authorUrl ?? "",
  language: v.language ?? "pt-BR",
}));

const SEED_PAST_EXAMS = PAST_EXAMS_SEED.map((e, index) => ({
  _id: makeSeedObjectId("300000000000000000", index),
  ...e,
  published: true,
}));

const SEED_EXAM_TAGS = EXAM_QUESTION_TAGS_SEED.map((t, index) => ({
  _id: makeSeedObjectId("400000000000000000", index),
  ...t,
  area: t.area || "matematica",
  published: true,
}));

function sortPt(list: string[]): string[] {
  return list
    .filter((v) => v.trim().length > 0)
    .sort((a, b) => a.localeCompare(b, "pt-BR", { numeric: true }));
}

function shuffleArray<T>(list: T[]): T[] {
  const copy = [...list];
  for (let i = copy.length - 1; i > 0; i -= 1) {
    const j = Math.floor(Math.random() * (i + 1));
    [copy[i], copy[j]] = [copy[j], copy[i]];
  }
  return copy;
}

// ---------- Questões Autorais ----------
export function querySeedQuestions(params: {
  olympiad?: string;
  level?: string;
  topic?: string;
  subtopic?: string;
  competency?: string;
  difficulty?: string;
  q?: string;
  page: number;
  limit: number;
}) {
  const published = SEED_QUESTIONS.filter(
    (q) => q.published && q.isOriginal !== false && q.deletedAt === null
  );
  const filtered = published.filter((q) => {
    if (params.olympiad && q.olympiad !== params.olympiad) return false;
    if (params.level && q.level !== params.level) return false;
    if (params.topic && q.topic !== params.topic) return false;
    if (params.subtopic && q.subtopic.toLowerCase() !== params.subtopic) return false;
    if (params.competency && q.competency.toUpperCase() !== params.competency) return false;
    if (params.difficulty && q.difficulty !== params.difficulty) return false;
    if (
      params.q &&
      !matchesAllSearchTokens(params.q, [
        q.title,
        q.statement,
        q.olympiad,
        q.level,
        q.topic,
        q.subtopic,
        q.competency,
        q.difficulty,
        q.difficulty === "medio" ? "media" : "",
        q.sourceNote,
      ])
    ) {
      return false;
    }
    return true;
  });

  const total = filtered.length;
  const totalPages = Math.max(1, Math.ceil(total / params.limit));
  const skip = (params.page - 1) * params.limit;
  const items = filtered.slice(skip, skip + params.limit);

  const uniq = (vals: string[]) => sortPt(Array.from(new Set(vals.filter(Boolean))));
  const diffSet = new Set(published.map((q) => q.difficulty));

  return {
    items,
    total,
    page: params.page,
    limit: params.limit,
    totalPages,
    hasMore: skip + items.length < total,
    filters: {
      olympiads: uniq(published.map((q) => q.olympiad)),
      topics: uniq(published.map((q) => q.topic)),
      subtopics: uniq(published.map((q) => q.subtopic)),
      competencies: uniq(published.map((q) => q.competency)),
      levels: uniq(published.map((q) => q.level)),
      difficulties: QUESTION_DIFFICULTY_VALUES.filter((d) => diffSet.has(d)),
    },
  };
}

export function findSeedQuestionById(id: string) {
  return (
    SEED_QUESTIONS.find(
      (q) => q._id === id && q.published && q.isOriginal !== false && q.deletedAt === null
    ) || null
  );
}

// ---------- Simulados (exclusivamente questões autorais) ----------
export function querySeedSimuladoQuestions(params: {
  olympiad?: string;
  topic?: string;
  level?: string;
  difficulty?: string;
  count: number;
}) {
  const pool = SEED_QUESTIONS.filter((q) => {
    if (!q.published || q.isOriginal === false || q.deletedAt !== null) return false;
    if (q.type !== "multipla_escolha") return false;
    if (!q.correctOption || !Array.isArray(q.options) || q.options.length < 2) return false;
    if (params.olympiad && params.olympiad !== "misto" && q.olympiad !== params.olympiad) {
      return false;
    }
    if (params.topic && q.topic !== params.topic) return false;
    if (params.level && q.level !== params.level) return false;
    if (params.difficulty && params.difficulty !== "todas" && q.difficulty !== params.difficulty) {
      return false;
    }
    return true;
  });

  const selected = shuffleArray(pool)
    .slice(0, params.count)
    .map((q) => {
      const { correctOption: _c, hint: _h, authorSolution: _s, ...publicQuestion } = q;
      return publicQuestion;
    });

  return {
    items: selected,
    totalAvailable: pool.length,
    requested: params.count,
  };
}

export function scoreSeedSimuladoSubmission(data: {
  questionIds: string[];
  answers: Array<{ questionId: string; selectedOption: string }>;
}) {
  const uniqueIds = Array.from(new Set(data.questionIds));
  const byId = new Map(
    SEED_QUESTIONS.filter((q) => q.published && q.isOriginal !== false).map((q) => [q._id, q])
  );
  const selectedMap = new Map<string, string>();
  for (const ans of data.answers) {
    selectedMap.set(ans.questionId, ans.selectedOption.trim().toUpperCase());
  }

  const scoredAnswers: ScoredAnswerEntry[] = [];
  const review: Array<{
    questionId: string;
    correctOption: string;
    hint: string;
    authorSolution: string;
  }> = [];

  for (const qId of uniqueIds) {
    const q = byId.get(qId);
    if (!q) continue;
    const chosen = selectedMap.get(qId) || "";
    const correctOpt = (q.correctOption || "").trim().toUpperCase();
    const isCorrect = Boolean(chosen && correctOpt && chosen === correctOpt);
    const difficulty =
      q.difficulty === "facil" || q.difficulty === "dificil" ? q.difficulty : "medio";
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

// ---------- Videoaulas e Cursos ----------
export function querySeedVideos(params: {
  topic?: string;
  area?: string;
  olympiad?: string;
  difficulty?: string;
  platform?: string;
  format?: string;
  duration?: "curta" | "media" | "longa";
  q?: string;
  page: number;
  limit: number;
}) {
  const published = SEED_VIDEOS.filter((v) => v.published);
  const filtered = published
    .filter((v) => {
      if (params.topic && v.topic !== params.topic) return false;
      if (params.area && v.area !== params.area) return false;
      if (params.olympiad && !v.olympiads.includes(params.olympiad)) return false;
      if (params.difficulty && v.difficulty !== params.difficulty) return false;
      if (params.platform && v.platform !== params.platform) return false;
      if (params.format && v.format !== params.format) return false;
      if (params.duration === "curta" && v.durationMinutes > 15) return false;
      if (
        params.duration === "media" &&
        (v.durationMinutes <= 15 || v.durationMinutes > 45)
      ) {
        return false;
      }
      if (params.duration === "longa" && v.durationMinutes <= 45) return false;
      if (
        params.q &&
        !matchesAllSearchTokens(params.q, [
          v.title,
          v.description,
          v.author,
          v.topic,
          v.platform,
          v.format,
          v.area,
          v.olympiads.join(" "),
          v.difficulty,
          v.difficulty === "medio" ? "media" : "",
        ])
      ) {
        return false;
      }
      return true;
    })
    .sort(
      (a, b) =>
        a.area.localeCompare(b.area) ||
        a.topic.localeCompare(b.topic) ||
        a.difficulty.localeCompare(b.difficulty) ||
        a.durationMinutes - b.durationMinutes
    );

  const total = filtered.length;
  const totalPages = Math.max(1, Math.ceil(total / params.limit));
  const skip = (params.page - 1) * params.limit;
  const items = filtered.slice(skip, skip + params.limit);

  const topics = sortPt(Array.from(new Set(published.map((v) => v.topic))));
  const platforms = new Set(published.map((v) => v.platform));
  const formats = new Set(published.map((v) => v.format));
  const difficulties = new Set(published.map((v) => v.difficulty));
  const areas = new Set(published.map((v) => v.area));
  const olympiads = sortPt(
    Array.from(new Set(published.flatMap((v) => v.olympiads)))
  );

  return {
    items,
    total,
    page: params.page,
    limit: params.limit,
    totalPages,
    hasMore: skip + items.length < total,
    filters: {
      topics,
      platforms: VIDEO_PLATFORMS.filter((p) => platforms.has(p)),
      formats: VIDEO_FORMATS.filter((f) => formats.has(f)),
      difficulties: VIDEO_DIFFICULTIES.filter((d) => difficulties.has(d)),
      areas: VIDEO_AREAS.filter((a) => areas.has(a)),
      olympiads,
    },
  };
}

export function findSeedVideoById(id: string) {
  return SEED_VIDEOS.find((v) => v._id === id && v.published) || null;
}

// ---------- Provas Antigas Oficiais ----------
export function querySeedPastExams(
  slug: string,
  params: { year?: number; level?: string; phase?: string; q?: string }
) {
  const base = SEED_PAST_EXAMS.filter((e) => e.olympiad === slug && e.published);
  const items = base
    .filter((e) => {
      if (params.year !== undefined && e.year !== params.year) return false;
      if (params.level && e.level !== params.level) return false;
      if (params.phase && e.phase !== params.phase) return false;
      if (
        params.q &&
        !matchesAllSearchTokens(params.q, [
          e.olympiad,
          e.year,
          e.edition,
          e.phase,
          e.level,
          e.variant,
        ])
      ) {
        return false;
      }
      return true;
    })
    .sort(
      (a, b) =>
        b.year - a.year ||
        a.phase.localeCompare(b.phase, "pt-BR", { numeric: true }) ||
        a.level.localeCompare(b.level, "pt-BR", { numeric: true }) ||
        a.variant.localeCompare(b.variant, "pt-BR", { numeric: true })
    );

  const years = Array.from(new Set(base.map((e) => e.year))).sort((a, b) => b - a);
  const levels = sortPt(Array.from(new Set(base.map((e) => e.level))));
  const phases = sortPt(Array.from(new Set(base.map((e) => e.phase))));

  return {
    olympiad: slug,
    items,
    total: items.length,
    filters: {
      years,
      levels,
      phases,
    },
  };
}

// ---------- Questões Oficiais Mapeadas (ExamQuestionTag) ----------
export interface SeedExamFilters {
  area: string[];
  olympiad: string[];
  year: number[];
  level: string[];
  phase: string[];
  topic: string[];
  subtopic: string[];
  difficulty: string[];
  q?: string;
}

type SeedFacetField =
  | "area"
  | "olympiad"
  | "year"
  | "level"
  | "phase"
  | "topic"
  | "subtopic"
  | "difficulty";

function matchesExamTag(
  item: (typeof SEED_EXAM_TAGS)[number],
  parsed: SeedExamFilters,
  exclude?: SeedFacetField
): boolean {
  if (!item.published) return false;
  if (exclude !== "area" && parsed.area.length > 0 && !parsed.area.includes(item.area)) {
    return false;
  }
  if (
    exclude !== "olympiad" &&
    parsed.olympiad.length > 0 &&
    !parsed.olympiad.includes(item.olympiad)
  ) {
    return false;
  }
  if (exclude !== "year" && parsed.year.length > 0 && !parsed.year.includes(item.year)) {
    return false;
  }
  if (exclude !== "level" && parsed.level.length > 0 && !parsed.level.includes(item.level)) {
    return false;
  }
  if (exclude !== "phase" && parsed.phase.length > 0 && !parsed.phase.includes(item.phase)) {
    return false;
  }
  if (exclude !== "topic" && parsed.topic.length > 0 && !parsed.topic.includes(item.topic)) {
    return false;
  }
  if (
    exclude !== "subtopic" &&
    parsed.subtopic.length > 0 &&
    !item.subtopics.some((s) => parsed.subtopic.includes(s))
  ) {
    return false;
  }
  if (
    exclude !== "difficulty" &&
    parsed.difficulty.length > 0 &&
    !parsed.difficulty.includes(item.difficulty)
  ) {
    return false;
  }
  if (parsed.q) {
    const tokens = tokenizeSearchQuery(parsed.q);
    if (tokens.length > 0) {
      const qNumStr = String(item.questionNumber);
      const qCode = `q${qNumStr.padStart(2, "0")} q${qNumStr} questao ${qNumStr}`;
      const haystack = normalizeSearchText(
        [
          item.olympiad,
          item.year,
          item.phase,
          item.level,
          qCode,
          item.title,
          item.summary,
          item.topic,
          item.topic.replace(/-/g, " "),
          item.subtopics.join(" "),
          item.subtopics.join(" ").replace(/-/g, " "),
          item.difficulty,
          item.difficulty === "medio" ? "media" : "",
        ].join(" ")
      );
      for (const token of tokens) {
        const parsedNum = parseQuestionNumberToken(token);
        const matchesNum = parsedNum !== null && item.questionNumber === parsedNum;
        if (!matchesNum && !haystack.includes(token)) {
          return false;
        }
      }
    }
  }
  return true;
}

export function computeSeedExamFacets(parsed: SeedExamFilters) {
  const areaOrder = new Map<string, number>(EXAM_AREAS.map((a, i) => [a, i]));
  const topicOrder = new Map<string, number>(ALL_EXAM_TOPICS.map((t, i) => [t, i]));
  const diffOrder = new Map<string, number>(
    QUESTION_DIFFICULTIES.map((d, i) => [d, i])
  );

  const countField = <T extends string | number>(
    field: SeedFacetField,
    getter: (item: (typeof SEED_EXAM_TAGS)[number]) => T,
    compare: (a: { value: T; count: number }, b: { value: T; count: number }) => number
  ) => {
    const map = new Map<T, number>();
    for (const item of SEED_EXAM_TAGS) {
      if (!matchesExamTag(item, parsed, field)) continue;
      const val = getter(item);
      map.set(val, (map.get(val) || 0) + 1);
    }
    return Array.from(map.entries())
      .map(([value, count]) => ({ value, count }))
      .sort(compare);
  };

  const subtopicMap = new Map<string, number>();
  let total = 0;
  for (const item of SEED_EXAM_TAGS) {
    if (matchesExamTag(item, parsed)) total += 1;
    if (matchesExamTag(item, parsed, "subtopic")) {
      for (const sub of item.subtopics) {
        subtopicMap.set(sub, (subtopicMap.get(sub) || 0) + 1);
      }
    }
  }

  const facets = {
    areas: countField(
      "area",
      (i) => i.area,
      (a, b) => (areaOrder.get(a.value) ?? 99) - (areaOrder.get(b.value) ?? 99)
    ),
    olympiads: countField("olympiad", (i) => i.olympiad, (a, b) =>
      a.value.localeCompare(b.value, "pt-BR")
    ),
    years: countField("year", (i) => i.year, (a, b) => b.value - a.value),
    levels: countField("level", (i) => i.level, (a, b) =>
      a.value.localeCompare(b.value, "pt-BR", { numeric: true })
    ),
    phases: countField("phase", (i) => i.phase, (a, b) =>
      a.value.localeCompare(b.value, "pt-BR", { numeric: true })
    ),
    topics: countField(
      "topic",
      (i) => i.topic,
      (a, b) => (topicOrder.get(a.value) ?? 99) - (topicOrder.get(b.value) ?? 99)
    ),
    subtopics: Array.from(subtopicMap.entries())
      .map(([value, count]) => ({ value, count }))
      .sort((a, b) =>
        b.count !== a.count
          ? b.count - a.count
          : a.value.localeCompare(b.value, "pt-BR")
      ),
    difficulties: countField(
      "difficulty",
      (i) => i.difficulty,
      (a, b) => (diffOrder.get(a.value) ?? 99) - (diffOrder.get(b.value) ?? 99)
    ),
  };

  return {
    total,
    facets,
    filters: {
      areas: facets.areas.map((o) => o.value),
      olympiads: facets.olympiads.map((o) => o.value),
      years: facets.years.map((o) => o.value),
      levels: facets.levels.map((o) => o.value),
      phases: facets.phases.map((o) => o.value),
      topics: facets.topics.map((o) => o.value),
      subtopics: facets.subtopics.map((o) => o.value),
      difficulties: facets.difficulties.map((o) => o.value),
    },
  };
}

export function querySeedExamQuestions(
  parsed: SeedExamFilters,
  limit: number,
  skip = 0
) {
  const facetData = computeSeedExamFacets(parsed);
  const items = SEED_EXAM_TAGS.filter((item) => matchesExamTag(item, parsed))
    .sort(
      (a, b) =>
        b.year - a.year ||
        a.phase.localeCompare(b.phase, "pt-BR", { numeric: true }) ||
        a.level.localeCompare(b.level, "pt-BR", { numeric: true }) ||
        a.questionNumber - b.questionNumber
    )
    .slice(skip, skip + limit);

  return {
    items,
    total: facetData.total,
    returned: items.length,
    skip,
    limit,
    hasMore: skip + items.length < facetData.total,
    facets: facetData.facets,
    filters: facetData.filters,
  };
}

export function getSeedExamQuestionsSummary(requestedAreas: string[]) {
  const seedTopics: readonly string[] =
    requestedAreas.length === 1 && requestedAreas[0] === "matematica"
      ? MATH_TOPICS
      : requestedAreas.every((a) => a === "astronomia" || a === "astronautica")
        ? OBA_TOPICS
        : ALL_EXAM_TOPICS;

  const counts: Record<string, number> = {};
  for (const topic of seedTopics) {
    counts[topic] = 0;
  }

  let total = 0;
  for (const item of SEED_EXAM_TAGS) {
    if (!item.published) continue;
    if (requestedAreas.length > 0 && !requestedAreas.includes(item.area)) continue;
    counts[item.topic] = (counts[item.topic] || 0) + 1;
    total += 1;
  }

  return { counts, total };
}

export function findSeedExamQuestionById(id: string) {
  return SEED_EXAM_TAGS.find((t) => t._id === id && t.published) || null;
}
