import { MATEMATICA_TOPICOS, OBA_TOPICOS } from "../config/navigation";
import { getTrackAllStepIds } from "../data/studyTracks";
import type {
  QuestionProgressEntry,
  SimuladoAttemptItem,
  StudyGoals,
  StudyTrack,
  StudyTrackModule,
  StudyTrackStatus,
  StudyTrackStep,
  TrackProgressEntry,
  VideoProgressEntry,
} from "../types";

export const STUDY_TIMEZONE = "America/Sao_Paulo";
export const LOCAL_SIMULADO_HISTORY_KEY = "preparolimpia_simulado_history_v1";

export const DEFAULT_STUDY_GOALS: StudyGoals = {
  weeklyQuestionsTarget: 10,
  weeklyVideosTarget: 2,
  weeklyModulesTarget: 1,
  timezone: STUDY_TIMEZONE,
};

const TOPIC_LABELS: Record<string, string> = Object.fromEntries([
  ...MATEMATICA_TOPICOS.map((t) => [t.slug, t.label]),
  ...OBA_TOPICOS.map((t) => [t.slug, t.shortLabel]),
]);

export function formatStudyTopicLabel(slug: string): string {
  if (TOPIC_LABELS[slug]) return TOPIC_LABELS[slug];
  return slug
    .replace(/[-_]+/g, " ")
    .replace(/^\w/, (ch) => ch.toUpperCase());
}

export function getStudyDateKey(dateInput: Date | string = new Date()): string {
  const date = typeof dateInput === "string" ? new Date(dateInput) : dateInput;
  if (Number.isNaN(date.getTime())) {
    return new Date().toISOString().slice(0, 10);
  }
  try {
    return new Intl.DateTimeFormat("en-CA", {
      timeZone: STUDY_TIMEZONE,
      year: "numeric",
      month: "2-digit",
      day: "2-digit",
    }).format(date);
  } catch {
    return date.toISOString().slice(0, 10);
  }
}

export function shiftDateKey(dateKey: string, deltaDays: number): string {
  const [year, month, day] = dateKey.split("-").map(Number);
  const utc = new Date(Date.UTC(year, month - 1, day + deltaDays));
  return utc.toISOString().slice(0, 10);
}

export function getCurrentWeekStartKey(now: Date = new Date()): string {
  const todayKey = getStudyDateKey(now);
  const [year, month, day] = todayKey.split("-").map(Number);
  const utc = new Date(Date.UTC(year, month - 1, day));
  const weekday = utc.getUTCDay(); // 0 = domingo, 1 = segunda
  const diffFromMonday = weekday === 0 ? -6 : 1 - weekday;
  return shiftDateKey(todayKey, diffFromMonday);
}

export function formatShortWeekday(dateKey: string): string {
  const [year, month, day] = dateKey.split("-").map(Number);
  const utc = new Date(Date.UTC(year, month - 1, day, 12, 0, 0));
  try {
    return new Intl.DateTimeFormat("pt-BR", {
      weekday: "short",
      timeZone: "UTC",
    })
      .format(utc)
      .replace(".", "")
      .toUpperCase();
  } catch {
    return dateKey.slice(8, 10);
  }
}

export function formatShortDate(dateKey: string): string {
  const [, month, day] = dateKey.split("-");
  return `${day}/${month}`;
}

export const MAX_LOCAL_SIMULADO_HISTORY = 30;

export function loadLocalSimuladoHistory(): SimuladoAttemptItem[] {
  try {
    const raw = localStorage.getItem(LOCAL_SIMULADO_HISTORY_KEY);
    if (!raw) return [];
    const parsed = JSON.parse(raw);
    return Array.isArray(parsed)
      ? (parsed as SimuladoAttemptItem[]).slice(0, MAX_LOCAL_SIMULADO_HISTORY)
      : [];
  } catch {
    return [];
  }
}

export function saveLocalSimuladoHistory(items: SimuladoAttemptItem[]): void {
  try {
    localStorage.setItem(
      LOCAL_SIMULADO_HISTORY_KEY,
      JSON.stringify(items.slice(0, MAX_LOCAL_SIMULADO_HISTORY))
    );
  } catch {
    // ignore storage errors
  }
}

export function mergeSimuladoHistory(
  remote: SimuladoAttemptItem[],
  local: SimuladoAttemptItem[],
  limit = 50
): SimuladoAttemptItem[] {
  const byId = new Map<string, SimuladoAttemptItem>();
  const remoteSignatures = new Set<string>();

  for (const item of remote) {
    if (!item || !item._id) continue;
    byId.set(item._id, item);
    remoteSignatures.add(
      `${item.title}|${item.totalQuestions}|${item.correctCount}|${item.completedAt}`
    );
  }

  for (const item of local) {
    if (!item || !item._id) continue;
    if (byId.has(item._id)) continue;
    const signature = `${item.title}|${item.totalQuestions}|${item.correctCount}|${item.completedAt}`;
    if (remoteSignatures.has(signature)) continue;
    byId.set(item._id, item);
  }

  return Array.from(byId.values())
    .sort((a, b) => {
      const timeB = Date.parse(b.completedAt || "");
      const timeA = Date.parse(a.completedAt || "");
      return (Number.isNaN(timeB) ? 0 : timeB) - (Number.isNaN(timeA) ? 0 : timeA);
    })
    .slice(0, limit);
}

export function collectStudyActivityDates(params: {
  questionProgress: QuestionProgressEntry[];
  videoProgress: VideoProgressEntry[];
  trackProgress: TrackProgressEntry[];
  extraDates?: string[];
  simuladoHistory?: SimuladoAttemptItem[];
}): string[] {
  const set = new Set<string>();
  const todayKey = getStudyDateKey();

  for (const date of params.extraDates || []) {
    if (/^\d{4}-\d{2}-\d{2}$/.test(date) && date <= todayKey) {
      set.add(date);
    }
  }

  for (const q of params.questionProgress) {
    if (q.answeredAt) {
      const key = getStudyDateKey(q.answeredAt);
      if (key <= todayKey) set.add(key);
    }
  }

  for (const v of params.videoProgress) {
    if (v.watched && v.updatedAt) {
      const key = getStudyDateKey(v.updatedAt);
      if (key <= todayKey) set.add(key);
    }
  }

  for (const t of params.trackProgress) {
    if (t.completedStepIds.length > 0 && t.lastActivityAt) {
      const key = getStudyDateKey(t.lastActivityAt);
      if (key <= todayKey) set.add(key);
    }
  }

  for (const s of params.simuladoHistory || []) {
    if (s.completedAt) {
      const key = getStudyDateKey(s.completedAt);
      if (key <= todayKey) set.add(key);
    }
  }

  return Array.from(set).sort();
}

export interface StreakSummary {
  currentStreak: number;
  longestStreak: number;
  studiedToday: boolean;
  totalStudyDays: number;
  last7Days: Array<{
    dateKey: string;
    weekday: string;
    dayLabel: string;
    active: boolean;
    isToday: boolean;
  }>;
}

export function computeStreak(
  activityDates: string[],
  now: Date = new Date()
): StreakSummary {
  const todayKey = getStudyDateKey(now);
  const uniqueSet = new Set(
    activityDates.filter((d) => /^\d{4}-\d{2}-\d{2}$/.test(d) && d <= todayKey)
  );
  const sorted = Array.from(uniqueSet).sort();
  const studiedToday = uniqueSet.has(todayKey);

  // Sequência atual: se estudou hoje começa hoje; senão permite manter viva se estudou ontem.
  let currentStreak = 0;
  let cursor = studiedToday ? todayKey : shiftDateKey(todayKey, -1);
  if (uniqueSet.has(cursor)) {
    while (uniqueSet.has(cursor)) {
      currentStreak += 1;
      cursor = shiftDateKey(cursor, -1);
    }
  }

  // Recorde histórico de dias consecutivos
  let longestStreak = 0;
  let running = 0;
  let prevKey: string | null = null;
  for (const dateKey of sorted) {
    if (prevKey && shiftDateKey(prevKey, 1) === dateKey) {
      running += 1;
    } else {
      running = 1;
    }
    if (running > longestStreak) longestStreak = running;
    prevKey = dateKey;
  }

  const last7Days = Array.from({ length: 7 }, (_, index) => {
    const offset = index - 6;
    const dateKey = shiftDateKey(todayKey, offset);
    return {
      dateKey,
      weekday: formatShortWeekday(dateKey),
      dayLabel: formatShortDate(dateKey),
      active: uniqueSet.has(dateKey),
      isToday: offset === 0,
    };
  });

  return {
    currentStreak,
    longestStreak,
    studiedToday,
    totalStudyDays: sorted.length,
    last7Days,
  };
}

export interface TrackComputedStats {
  track: StudyTrack;
  entry?: TrackProgressEntry;
  status: "not_started" | StudyTrackStatus;
  completedSteps: number;
  totalSteps: number;
  percent: number;
  completedModules: number;
  totalModules: number;
  nextStep: StudyTrackStep | null;
  nextModule: StudyTrackModule | null;
}

export function computeTrackStats(
  track: StudyTrack,
  entry?: TrackProgressEntry
): TrackComputedStats {
  const allStepIds = getTrackAllStepIds(track);
  const allSet = new Set(allStepIds);
  const completedSet = new Set(
    (entry?.completedStepIds || []).filter((id) => allSet.has(id))
  );
  const totalSteps = allStepIds.length;
  const completedSteps = completedSet.size;
  const percent =
    totalSteps > 0 ? Math.round((completedSteps / totalSteps) * 100) : 0;

  let completedModules = 0;
  let nextStep: StudyTrackStep | null = null;
  let nextModule: StudyTrackModule | null = null;

  for (const mod of track.modules) {
    const modDone = mod.steps.every((step) => completedSet.has(step.id));
    if (modDone && mod.steps.length > 0) {
      completedModules += 1;
    }
    if (!nextStep) {
      const pending = mod.steps.find((step) => !completedSet.has(step.id));
      if (pending) {
        nextStep = pending;
        nextModule = mod;
      }
    }
  }

  let status: "not_started" | StudyTrackStatus = "not_started";
  if (entry) {
    if (completedSteps >= totalSteps && totalSteps > 0) {
      status = "completed";
    } else {
      status = entry.status;
    }
  }

  return {
    track,
    entry,
    status,
    completedSteps,
    totalSteps,
    percent,
    completedModules,
    totalModules: track.modules.length,
    nextStep,
    nextModule,
  };
}

export interface WeeklyGoalsProgress {
  weekStartKey: string;
  weekEndKey: string;
  questionsDone: number;
  questionsTarget: number;
  questionsPercent: number;
  videosDone: number;
  videosTarget: number;
  videosPercent: number;
  modulesDone: number;
  modulesTarget: number;
  modulesPercent: number;
}

export function computeWeeklyProgress(params: {
  goals: StudyGoals;
  questionProgress: QuestionProgressEntry[];
  videoProgress: VideoProgressEntry[];
  trackProgress: TrackProgressEntry[];
  tracks: StudyTrack[];
  now?: Date;
}): WeeklyGoalsProgress {
  const weekStartKey = getCurrentWeekStartKey(params.now);
  const weekEndKey = shiftDateKey(weekStartKey, 6);

  const questionsDone = params.questionProgress.filter((q) => {
    const key = getStudyDateKey(q.answeredAt);
    return key >= weekStartKey && key <= weekEndKey;
  }).length;

  const videosDone = params.videoProgress.filter((v) => {
    if (!v.watched) return false;
    const key = getStudyDateKey(v.updatedAt);
    return key >= weekStartKey && key <= weekEndKey;
  }).length;

  // Módulos concluídos contabilizados a partir das trilhas com atividade nesta semana.
  const modulesDone = params.tracks.reduce((acc, track) => {
    const entry = params.trackProgress.find((item) => item.trackId === track.id);
    if (!entry) return acc;
    const stats = computeTrackStats(track, entry);
    const activeDate = entry.lastActivityAt || entry.updatedAt;
    const dateKey = activeDate ? getStudyDateKey(activeDate) : "";
    if (dateKey >= weekStartKey && dateKey <= weekEndKey) {
      return acc + stats.completedModules;
    }
    return acc;
  }, 0);

  const toPct = (done: number, target: number) =>
    target > 0 ? Math.min(100, Math.round((done / target) * 100)) : 0;

  return {
    weekStartKey,
    weekEndKey,
    questionsDone,
    questionsTarget: params.goals.weeklyQuestionsTarget,
    questionsPercent: toPct(questionsDone, params.goals.weeklyQuestionsTarget),
    videosDone,
    videosTarget: params.goals.weeklyVideosTarget,
    videosPercent: toPct(videosDone, params.goals.weeklyVideosTarget),
    modulesDone,
    modulesTarget: params.goals.weeklyModulesTarget,
    modulesPercent: toPct(modulesDone, params.goals.weeklyModulesTarget),
  };
}

export interface WeakAreaItem {
  id: string;
  label: string;
  source: "simulado" | "trilha";
  detail: string;
  actionLabel: string;
  to: string;
  priority: number;
}

export function computeWeakAreas(params: {
  simuladoHistory: SimuladoAttemptItem[];
  trackProgress: TrackProgressEntry[];
  tracks: StudyTrack[];
}): WeakAreaItem[] {
  const byTopicMap = new Map<string, { total: number; correct: number }>();

  for (const attempt of params.simuladoHistory) {
    for (const item of attempt.byTopic || []) {
      const prev = byTopicMap.get(item.topic) || { total: 0, correct: 0 };
      byTopicMap.set(item.topic, {
        total: prev.total + item.total,
        correct: prev.correct + item.correct,
      });
    }
  }

  const weakFromSimulados: WeakAreaItem[] = [];
  for (const [topic, stats] of byTopicMap.entries()) {
    if (stats.total <= 0) continue;
    const accuracy = Math.round((stats.correct / stats.total) * 100);
    if (accuracy < 75) {
      const isOba = topic.startsWith("astronomia") || topic.startsWith("astronautica");
      weakFromSimulados.push({
        id: `sim-topic-${topic}`,
        label: formatStudyTopicLabel(topic),
        source: "simulado",
        detail: `${stats.correct}/${stats.total} acertos (${accuracy}%) nos simulados registrados.`,
        actionLabel: "Revisar tema",
        to: isOba
          ? `/atividades/astronomia/oba/${topic}`
          : `/atividades/matematica/conteudos/${topic}`,
        priority: accuracy,
      });
    }
  }

  weakFromSimulados.sort((a, b) => a.priority - b.priority);

  const weakFromTracks: WeakAreaItem[] = [];
  for (const entry of params.trackProgress) {
    if (entry.status === "completed") continue;
    const track = params.tracks.find((t) => t.id === entry.trackId);
    if (!track) continue;
    const stats = computeTrackStats(track, entry);
    if (stats.nextStep && stats.nextModule) {
      weakFromTracks.push({
        id: `track-next-${track.id}`,
        label: stats.nextModule.title,
        source: "trilha",
        detail: `Pendente em ${track.title} · próxima etapa: ${stats.nextStep.title}.`,
        actionLabel: "Abrir etapa",
        to: stats.nextStep.to,
        priority: 80 + stats.percent,
      });
    }
  }

  return [...weakFromSimulados, ...weakFromTracks].slice(0, 6);
}

export interface StudyBadge {
  id: string;
  title: string;
  description: string;
  criteria: string;
  unlocked: boolean;
  current: number;
  target: number;
}

export function computeBadges(params: {
  questionProgress: QuestionProgressEntry[];
  videoProgress: VideoProgressEntry[];
  trackProgress: TrackProgressEntry[];
  tracks: StudyTrack[];
  simuladoHistory: SimuladoAttemptItem[];
  streak: StreakSummary;
}): StudyBadge[] {
  const questionsSolved = params.questionProgress.length;
  const videosWatched = params.videoProgress.filter((v) => v.watched).length;
  const simuladosDone = params.simuladoHistory.length;
  const tracksStarted = params.trackProgress.length;
  const tracksCompleted = params.tracks.filter((track) => {
    const entry = params.trackProgress.find((t) => t.trackId === track.id);
    return entry && computeTrackStats(track, entry).status === "completed";
  }).length;
  const bestStreak = Math.max(params.streak.currentStreak, params.streak.longestStreak);

  return [
    {
      id: "primeira-questao",
      title: "Primeira Questão",
      description: "Deu o primeiro passo prático resolvendo uma questão autoral.",
      criteria: "Resolver 1 questão",
      unlocked: questionsSolved >= 1,
      current: Math.min(questionsSolved, 1),
      target: 1,
    },
    {
      id: "ritmo-prova",
      title: "Ritmo de Prova",
      description: "Manteve constância resolvendo uma bateria sólida de problemas.",
      criteria: "Resolver 10 questões",
      unlocked: questionsSolved >= 10,
      current: Math.min(questionsSolved, 10),
      target: 10,
    },
    {
      id: "primeira-aula",
      title: "Olhar de Aula",
      description: "Concluiu sua primeira videoaula recomendada.",
      criteria: "Assistir a 1 videoaula",
      unlocked: videosWatched >= 1,
      current: Math.min(videosWatched, 1),
      target: 1,
    },
    {
      id: "primeiro-simulado",
      title: "Primeiro Simulado",
      description: "Testou tempo e estratégia em um simulado completo.",
      criteria: "Concluir 1 simulado",
      unlocked: simuladosDone >= 1,
      current: Math.min(simuladosDone, 1),
      target: 1,
    },
    {
      id: "primeira-trilha",
      title: "Rota Definida",
      description: "Iniciou uma trilha anual de estudos organizada por semanas.",
      criteria: "Iniciar 1 trilha",
      unlocked: tracksStarted >= 1,
      current: Math.min(tracksStarted, 1),
      target: 1,
    },
    {
      id: "constancia-3",
      title: "Foco de 3 Dias",
      description: "Estudou em três dias consecutivos no fuso de Brasília.",
      criteria: "Sequência de 3 dias",
      unlocked: bestStreak >= 3,
      current: Math.min(bestStreak, 3),
      target: 3,
    },
    {
      id: "constancia-7",
      title: "Semana Completa",
      description: "Sustentou uma semana inteira de estudos diários.",
      criteria: "Sequência de 7 dias",
      unlocked: bestStreak >= 7,
      current: Math.min(bestStreak, 7),
      target: 7,
    },
    {
      id: "trilha-concluida",
      title: "Trilha Concluída",
      description: "Completou 100% dos módulos de uma trilha anual.",
      criteria: "Concluir 1 trilha",
      unlocked: tracksCompleted >= 1,
      current: Math.min(tracksCompleted, 1),
      target: 1,
    },
  ];
}
