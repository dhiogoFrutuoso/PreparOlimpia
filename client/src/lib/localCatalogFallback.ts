import { MATEMATICA_TOPICOS, OBA_TOPICOS } from "../config/navigation";
import { matchesSearchTokens, tokenizeSearchQuery } from "./searchFilter";
import type {
  ExamArea,
  ExamQuestionFacets,
  ExamQuestionFacetsResponse,
  ExamQuestionsResponse,
  ExamQuestionsSummaryResponse,
  ExamQuestionTagItem,
  PastExamItem,
  PastExamOlympiadSlug,
  PastExamsResponse,
  QuestionDifficulty,
  QuestionItem,
  QuestionsResponse,
  SimuladoAttemptItem,
  SimuladoDifficultyBreakdown,
  SimuladoQuestionReview,
  SimuladoQuestionsResponse,
  SimuladoSubmitPayload,
  SimuladoSubmitResponse,
  SimuladoTopicBreakdown,
  VideoFormat,
  VideoLessonItem,
  VideoPlatform,
  VideosResponse,
} from "../types";

type RawAuthorQuestion = Omit<QuestionItem, "_id">;
type RawVideoLesson = Omit<VideoLessonItem, "_id">;
type RawPastExam = Omit<PastExamItem, "_id">;
type RawExamTag = Omit<ExamQuestionTagItem, "_id">;

let authorQuestionsPromise: Promise<QuestionItem[]> | null = null;
let videoLessonsPromise: Promise<VideoLessonItem[]> | null = null;
let pastExamsPromise: Promise<PastExamItem[]> | null = null;
let examTagsPromise: Promise<ExamQuestionTagItem[]> | null = null;

function makeId(prefixHex: string, index: number): string {
  return `${prefixHex}${String(index + 1).padStart(24 - prefixHex.length, "0")}`;
}

async function fetchJson<T>(url: string): Promise<T> {
  const res = await fetch(url);
  if (!res.ok) {
    throw new Error(`Falha ao carregar catálogo local (${res.status}).`);
  }
  return (await res.json()) as T;
}

function loadAuthorQuestions(): Promise<QuestionItem[]> {
  if (!authorQuestionsPromise) {
    authorQuestionsPromise = fetchJson<RawAuthorQuestion[]>("/data/authorQuestions.json")
      .then((list) =>
        list
          .filter((item) => item.published !== false && item.isOriginal !== false)
          .map((item, idx) => ({
            ...item,
            _id: makeId("100000000000000000", idx),
            subtopic: item.subtopic ?? "",
            competency: item.competency ?? "",
            hint: item.hint ?? "",
            authorSolution: item.authorSolution ?? "",
            correctOption: item.correctOption ?? "",
            figure: item.figure ?? null,
          }))
      )
      .catch((err) => {
        authorQuestionsPromise = null;
        throw err;
      });
  }
  return authorQuestionsPromise;
}

function loadVideoLessons(): Promise<VideoLessonItem[]> {
  if (!videoLessonsPromise) {
    videoLessonsPromise = fetchJson<RawVideoLesson[]>("/data/videoLessons.json")
      .then((list) =>
        list
          .filter((item) => item.published !== false)
          .map((item, idx) => ({
            ...item,
            _id: makeId("200000000000000000", idx),
            authorUrl: item.authorUrl ?? "",
            language: item.language ?? "pt-BR",
          }))
      )
      .catch((err) => {
        videoLessonsPromise = null;
        throw err;
      });
  }
  return videoLessonsPromise;
}

function loadPastExams(): Promise<PastExamItem[]> {
  if (!pastExamsPromise) {
    pastExamsPromise = fetchJson<RawPastExam[]>("/data/pastExams.json")
      .then((list) =>
        list.map((item, idx) => ({
          ...item,
          _id: makeId("300000000000000000", idx),
          published: true,
        }))
      )
      .catch((err) => {
        pastExamsPromise = null;
        throw err;
      });
  }
  return pastExamsPromise;
}

function loadExamTags(): Promise<ExamQuestionTagItem[]> {
  if (!examTagsPromise) {
    examTagsPromise = fetchJson<RawExamTag[]>("/data/questionTags.json")
      .then((list) =>
        list.map((item, idx) => ({
          ...item,
          _id: makeId("400000000000000000", idx),
          area: (item.area || "matematica") as ExamArea,
          published: true,
        }))
      )
      .catch((err) => {
        examTagsPromise = null;
        throw err;
      });
  }
  return examTagsPromise;
}

function sortPt(values: string[]): string[] {
  return values
    .filter((v) => v.trim().length > 0)
    .sort((a, b) => a.localeCompare(b, "pt-BR", { numeric: true }));
}

function parseList(raw: string | undefined): string[] {
  if (!raw) return [];
  const out: string[] = [];
  for (const part of raw.split(",")) {
    const trimmed = part.trim();
    if (trimmed && !out.includes(trimmed)) out.push(trimmed);
  }
  return out;
}

function shuffle<T>(list: T[]): T[] {
  const copy = [...list];
  for (let i = copy.length - 1; i > 0; i -= 1) {
    const j = Math.floor(Math.random() * (i + 1));
    [copy[i], copy[j]] = [copy[j], copy[i]];
  }
  return copy;
}

export async function fallbackGetQuestions(
  params: Record<string, string> = {}
): Promise<QuestionsResponse> {
  const all = await loadAuthorQuestions();
  const olympiad = (params.olympiad || "").trim().toLowerCase();
  const level = (params.level || "").trim();
  const topic = (params.topic || "").trim();
  const subtopic = (params.subtopic || "").trim().toLowerCase();
  const competency = (params.competency || "").trim().toUpperCase();
  const difficulty = (params.difficulty || "").trim().toLowerCase();
  const searchTokens = tokenizeSearchQuery(params.q);
  const page = Math.max(1, Number.parseInt(params.page || "1", 10) || 1);
  const limit = Math.min(50, Math.max(1, Number.parseInt(params.limit || "10", 10) || 10));

  const filtered = all.filter((q) => {
    if (olympiad && q.olympiad !== olympiad) return false;
    if (level && q.level !== level) return false;
    if (topic && q.topic !== topic) return false;
    if (subtopic && (q.subtopic || "").toLowerCase() !== subtopic) return false;
    if (competency && (q.competency || "").toUpperCase() !== competency) return false;
    if (difficulty && q.difficulty !== difficulty) return false;
    if (
      searchTokens.length > 0 &&
      !matchesSearchTokens(searchTokens, [
        q.title,
        q.statement,
        q.olympiad,
        q.level,
        q.topic,
        q.subtopic,
        q.competency,
        q.difficulty,
        q.sourceNote,
      ])
    ) {
      return false;
    }
    return true;
  });

  const total = filtered.length;
  const totalPages = Math.max(1, Math.ceil(total / limit));
  const start = (page - 1) * limit;
  const items = filtered.slice(start, start + limit);
  const hasMore = start + items.length < total;

  const uniq = (arr: Array<string | undefined>) =>
    sortPt(Array.from(new Set(arr.filter((v): v is string => Boolean(v)))));
  const diffOrder: QuestionDifficulty[] = ["facil", "medio", "dificil"];
  const diffSet = new Set(all.map((q) => q.difficulty));

  return {
    items,
    total,
    page,
    limit,
    totalPages,
    hasMore,
    filters: {
      olympiads: uniq(all.map((q) => q.olympiad)),
      topics: uniq(all.map((q) => q.topic)),
      subtopics: uniq(all.map((q) => q.subtopic)),
      competencies: uniq(all.map((q) => q.competency)),
      levels: uniq(all.map((q) => q.level)),
      difficulties: diffOrder.filter((d) => diffSet.has(d)),
    },
  };
}

export async function fallbackGetVideos(
  params: Record<string, string> = {}
): Promise<VideosResponse> {
  const all = await loadVideoLessons();
  const topic = (params.topic || "").trim();
  const area = (params.area || "").trim().toLowerCase();
  const olympiad = (params.olympiad || "").trim().toLowerCase();
  const difficulty = (params.difficulty || "").trim().toLowerCase();
  const platform = (params.platform || "").trim().toLowerCase();
  const format = (params.format || "").trim().toLowerCase();
  const duration = (params.duration || "").trim().toLowerCase();
  const searchTokens = tokenizeSearchQuery(params.q);
  const page = Math.max(1, Number.parseInt(params.page || "1", 10) || 1);
  const limit = Math.min(60, Math.max(1, Number.parseInt(params.limit || "10", 10) || 10));

  const filtered = all
    .filter((v) => {
      if (topic && v.topic !== topic) return false;
      if (area && v.area !== area) return false;
      if (olympiad && !v.olympiads.includes(olympiad)) return false;
      if (difficulty && v.difficulty !== difficulty) return false;
      if (platform && v.platform !== platform) return false;
      if (format && v.format !== format) return false;
      if (duration === "curta" && v.durationMinutes > 15) return false;
      if (duration === "media" && (v.durationMinutes <= 15 || v.durationMinutes > 45)) {
        return false;
      }
      if (duration === "longa" && v.durationMinutes <= 45) return false;
      if (
        searchTokens.length > 0 &&
        !matchesSearchTokens(searchTokens, [
          v.title,
          v.description,
          v.author,
          v.topic,
          v.platform,
          v.format,
          v.area,
          v.difficulty,
          ...v.olympiads,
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
  const totalPages = Math.max(1, Math.ceil(total / limit));
  const start = (page - 1) * limit;
  const items = filtered.slice(start, start + limit);
  const hasMore = start + items.length < total;

  const allPlatforms: VideoPlatform[] = ["portal-obmep", "youtube", "khan-academy", "outro"];
  const allFormats: VideoFormat[] = ["aula", "curso"];
  const allDiffs: QuestionDifficulty[] = ["facil", "medio", "dificil"];
  const allAreas: ExamArea[] = ["matematica", "astronomia", "astronautica"];

  const platSet = new Set(all.map((v) => v.platform));
  const fmtSet = new Set(all.map((v) => v.format));
  const diffSet = new Set(all.map((v) => v.difficulty));
  const areaSet = new Set(all.map((v) => v.area));

  return {
    items,
    total,
    page,
    limit,
    totalPages,
    hasMore,
    filters: {
      topics: sortPt(Array.from(new Set(all.map((v) => v.topic)))),
      platforms: allPlatforms.filter((p) => platSet.has(p)),
      formats: allFormats.filter((f) => fmtSet.has(f)),
      difficulties: allDiffs.filter((d) => diffSet.has(d)),
      areas: allAreas.filter((a) => areaSet.has(a)),
      olympiads: sortPt(Array.from(new Set(all.flatMap((v) => v.olympiads)))),
    },
  };
}

export async function fallbackGetOlympiadExams(
  slug: PastExamOlympiadSlug,
  params: Record<string, string> = {}
): Promise<PastExamsResponse> {
  const all = await loadPastExams();
  const base = all.filter((e) => e.olympiad === slug);
  const yearFilter = params.year ? Number(params.year) : undefined;
  const levelFilter = (params.level || "").trim();
  const phaseFilter = (params.phase || "").trim();
  const searchTokens = tokenizeSearchQuery(params.q);

  const items = base
    .filter((e) => {
      if (yearFilter !== undefined && !Number.isNaN(yearFilter) && e.year !== yearFilter) {
        return false;
      }
      if (levelFilter && e.level !== levelFilter) return false;
      if (phaseFilter && e.phase !== phaseFilter) return false;
      if (
        searchTokens.length > 0 &&
        !matchesSearchTokens(searchTokens, [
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
        (a.variant || "").localeCompare(b.variant || "", "pt-BR", { numeric: true })
    );

  return {
    olympiad: slug,
    items,
    total: items.length,
    filters: {
      years: Array.from(new Set(base.map((e) => e.year))).sort((a, b) => b - a),
      levels: sortPt(Array.from(new Set(base.map((e) => e.level)))),
      phases: sortPt(Array.from(new Set(base.map((e) => e.phase)))),
    },
  };
}

type FacetField =
  | "area"
  | "olympiad"
  | "year"
  | "level"
  | "phase"
  | "topic"
  | "subtopic"
  | "difficulty";

function parseExamAreas(raw: string | undefined): string[] {
  const rawList = parseList(raw).map((v) => v.toLowerCase());
  const out: string[] = [];
  for (const item of rawList) {
    if (item === "oba") {
      if (!out.includes("astronomia")) out.push("astronomia");
      if (!out.includes("astronautica")) out.push("astronautica");
    } else if (!out.includes(item)) {
      out.push(item);
    }
  }
  return out;
}

function buildExamFacets(all: ExamQuestionTagItem[], params: Record<string, string>) {
  const areas = parseExamAreas(params.area);
  const olympiads = parseList(params.olympiad).map((v) => v.toLowerCase());
  const years = parseList(params.year)
    .map(Number)
    .filter((n) => Number.isInteger(n));
  const levels = parseList(params.level);
  const phases = parseList(params.phase);
  const topics = parseList(params.topic);
  const subtopics = parseList(params.subtopic);
  const difficulties = parseList(params.difficulty);
  const searchTokens = tokenizeSearchQuery(params.q);

  const matches = (item: ExamQuestionTagItem, exclude?: FacetField) => {
    const itemArea = item.area || "matematica";
    if (exclude !== "area" && areas.length > 0 && !areas.includes(itemArea)) return false;
    if (
      exclude !== "olympiad" &&
      olympiads.length > 0 &&
      !olympiads.includes(item.olympiad)
    ) {
      return false;
    }
    if (exclude !== "year" && years.length > 0 && !years.includes(item.year)) return false;
    if (exclude !== "level" && levels.length > 0 && !levels.includes(item.level)) {
      return false;
    }
    if (exclude !== "phase" && phases.length > 0 && !phases.includes(item.phase)) {
      return false;
    }
    if (exclude !== "topic" && topics.length > 0 && !topics.includes(item.topic)) {
      return false;
    }
    if (
      exclude !== "subtopic" &&
      subtopics.length > 0 &&
      !item.subtopics.some((s) => subtopics.includes(s))
    ) {
      return false;
    }
    if (
      exclude !== "difficulty" &&
      difficulties.length > 0 &&
      !difficulties.includes(item.difficulty)
    ) {
      return false;
    }
    if (
      searchTokens.length > 0 &&
      !matchesSearchTokens(
        searchTokens,
        [
          item.title,
          item.summary,
          item.olympiad,
          item.year,
          item.level,
          item.phase,
          item.topic,
          item.difficulty,
          `q${item.questionNumber}`,
          `q${String(item.questionNumber).padStart(2, "0")}`,
          ...item.subtopics,
        ],
        item.questionNumber
      )
    ) {
      return false;
    }
    return true;
  };

  const countField = <T extends string | number>(
    field: FacetField,
    getter: (item: ExamQuestionTagItem) => T,
    compare: (a: { value: T; count: number }, b: { value: T; count: number }) => number
  ) => {
    const map = new Map<T, number>();
    for (const item of all) {
      if (!matches(item, field)) continue;
      const val = getter(item);
      map.set(val, (map.get(val) || 0) + 1);
    }
    return Array.from(map.entries())
      .map(([value, count]) => ({ value, count }))
      .sort(compare);
  };

  const topicOrder = new Map<string, number>([
    ...MATEMATICA_TOPICOS.map((t, i) => [t.slug, i] as [string, number]),
    ...OBA_TOPICOS.map((t, i) => [t.slug, i + 20] as [string, number]),
  ]);
  const diffOrder = new Map<string, number>([
    ["facil", 0],
    ["medio", 1],
    ["dificil", 2],
  ]);
  const areaOrder = new Map<string, number>([
    ["matematica", 0],
    ["astronomia", 1],
    ["astronautica", 2],
  ]);

  const subtopicMap = new Map<string, number>();
  const matching: ExamQuestionTagItem[] = [];
  for (const item of all) {
    if (matches(item)) matching.push(item);
    if (matches(item, "subtopic")) {
      for (const sub of item.subtopics) {
        subtopicMap.set(sub, (subtopicMap.get(sub) || 0) + 1);
      }
    }
  }

  const facets: ExamQuestionFacets = {
    areas: countField(
      "area",
      (i) => i.area || "matematica",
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
    matching,
    total: matching.length,
    facets,
    filters: {
      areas: (facets.areas || []).map((o) => o.value),
      olympiads: facets.olympiads.map((o) => o.value),
      years: facets.years.map((o) => o.value),
      levels: facets.levels.map((o) => o.value),
      phases: facets.phases.map((o) => o.value),
      topics: facets.topics.map((o) => o.value),
      subtopics: (facets.subtopics || []).map((o) => o.value),
      difficulties: facets.difficulties.map((o) => o.value),
    },
  };
}

export async function fallbackGetExamQuestions(
  params: Record<string, string> = {}
): Promise<ExamQuestionsResponse> {
  const all = await loadExamTags();
  const limit = Math.min(500, Math.max(1, Number.parseInt(params.limit || "10", 10) || 10));
  const skip = Math.max(0, Number.parseInt(params.skip || "0", 10) || 0);
  const { matching, total, facets, filters } = buildExamFacets(all, params);

  const items = matching
    .slice()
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
    total,
    returned: items.length,
    skip,
    limit,
    hasMore: skip + items.length < total,
    facets,
    filters,
  };
}

export async function fallbackGetExamQuestionFacets(
  params: Record<string, string> = {}
): Promise<ExamQuestionFacetsResponse> {
  const all = await loadExamTags();
  const { total, facets, filters } = buildExamFacets(all, params);
  return { total, facets, filters };
}

export async function fallbackGetExamQuestionsSummary(
  params: Record<string, string> = {}
): Promise<ExamQuestionsSummaryResponse> {
  const all = await loadExamTags();
  const areas = parseExamAreas(params.area);
  const requestedAreas = areas.length > 0 ? areas : ["matematica"];
  const counts: Record<string, number> = {};
  const seedSlugs =
    requestedAreas.length === 1 && requestedAreas[0] === "matematica"
      ? MATEMATICA_TOPICOS.map((t) => t.slug)
      : requestedAreas.every((a) => a === "astronomia" || a === "astronautica")
        ? OBA_TOPICOS.map((t) => t.slug)
        : [...MATEMATICA_TOPICOS.map((t) => t.slug), ...OBA_TOPICOS.map((t) => t.slug)];

  for (const slug of seedSlugs) counts[slug] = 0;

  let total = 0;
  for (const item of all) {
    const itemArea = item.area || "matematica";
    if (!requestedAreas.includes(itemArea)) continue;
    counts[item.topic] = (counts[item.topic] || 0) + 1;
    total += 1;
  }

  return { counts, total };
}

export async function fallbackGetSimuladoQuestions(
  params: Record<string, string> = {}
): Promise<SimuladoQuestionsResponse> {
  const all = await loadAuthorQuestions();
  const olympiad = (params.olympiad || "misto").trim().toLowerCase();
  const topic = (params.topic || "").trim();
  const level = (params.level || "").trim();
  const difficulty = (params.difficulty || "todas").trim().toLowerCase();
  const count = Math.min(30, Math.max(1, Number.parseInt(params.count || "5", 10) || 5));

  const pool = all.filter((q) => {
    if (q.isOriginal === false) return false;
    if (q.type !== "multipla_escolha") return false;
    if (!q.correctOption || !Array.isArray(q.options) || q.options.length < 2) return false;
    if (olympiad && olympiad !== "misto" && q.olympiad !== olympiad) return false;
    if (topic && q.topic !== topic) return false;
    if (level && q.level !== level) return false;
    if (difficulty && difficulty !== "todas" && q.difficulty !== difficulty) return false;
    return true;
  });

  const selected = shuffle(pool)
    .slice(0, count)
    .map((q) => {
      const { correctOption: _c, hint: _h, authorSolution: _s, ...pub } = q;
      return pub as QuestionItem;
    });

  return {
    items: selected,
    totalAvailable: pool.length,
    requested: count,
  };
}

export async function fallbackGradeSimuladoAttempt(
  payload: SimuladoSubmitPayload
): Promise<SimuladoSubmitResponse> {
  const all = await loadAuthorQuestions();
  const byId = new Map(all.map((q) => [q._id, q]));
  const answerMap = new Map(
    payload.answers.map((a) => [a.questionId, (a.selectedOption || "").trim().toUpperCase()])
  );

  const answers: SimuladoAttemptItem["answers"] = [];
  const review: SimuladoQuestionReview[] = [];

  for (const qId of Array.from(new Set(payload.questionIds))) {
    const q = byId.get(qId);
    if (!q) continue;
    const chosen = answerMap.get(qId) || "";
    const expected = (q.correctOption || "").trim().toUpperCase();
    answers.push({
      questionId: qId,
      selectedOption: chosen,
      correct: Boolean(chosen && expected && chosen === expected),
      topic: q.topic || "geral",
      difficulty: q.difficulty,
    });
    review.push({
      questionId: qId,
      correctOption: expected,
      hint: q.hint || "",
      authorSolution: q.authorSolution || "",
    });
  }

  const totalQuestions = answers.length;
  const correctCount = answers.filter((a) => a.correct).length;
  const accuracyPercent =
    totalQuestions > 0 ? Math.round((correctCount / totalQuestions) * 100) : 0;

  const topicMap = new Map<string, { total: number; correct: number }>();
  const diffMap = new Map<QuestionDifficulty, { total: number; correct: number }>();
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

  const byTopic: SimuladoTopicBreakdown[] = Array.from(topicMap.entries())
    .map(([topic, stats]) => ({
      topic,
      total: stats.total,
      correct: stats.correct,
      accuracyPercent: Math.round((stats.correct / stats.total) * 100),
    }))
    .sort((a, b) => a.topic.localeCompare(b.topic, "pt-BR"));

  const diffOrder: QuestionDifficulty[] = ["facil", "medio", "dificil"];
  const byDifficulty: SimuladoDifficultyBreakdown[] = diffOrder
    .filter((d) => diffMap.has(d))
    .map((d) => {
      const stats = diffMap.get(d)!;
      return {
        difficulty: d,
        total: stats.total,
        correct: stats.correct,
        accuracyPercent: Math.round((stats.correct / stats.total) * 100),
      };
    });

  return {
    attempt: {
      _id: `local-${Date.now()}`,
      title: payload.title,
      olympiad: payload.olympiad,
      level: payload.level,
      difficulty: payload.difficulty || "todas",
      questionIds: answers.map((a) => a.questionId),
      answers,
      totalQuestions,
      correctCount,
      accuracyPercent,
      timerEnabled: Boolean(payload.timerEnabled),
      timeLimitSeconds: payload.timerEnabled ? payload.timeLimitSeconds ?? null : null,
      elapsedSeconds: payload.elapsedSeconds ?? 0,
      byTopic,
      byDifficulty,
      completedAt: new Date().toISOString(),
    },
    review,
  };
}
