import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import {
  LuArrowLeft,
  LuBookOpenCheck,
  LuCheck,
  LuChevronLeft,
  LuChevronRight,
  LuClock,
  LuFlag,
  LuPause,
  LuPlay,
  LuRotateCcw,
  LuSquare,
  LuTrash2,
  LuX,
} from "react-icons/lu";
import { Link, useSearchParams } from "react-router-dom";
import { MathText } from "../../components/common/MathText";
import { Breadcrumb } from "../../components/layout/Breadcrumb";
import { MATEMATICA_TOPICOS, OBA_TOPICOS } from "../../config/navigation";
import { useAuth } from "../../context/AuthContext";
import { api } from "../../lib/api";
import type {
  QuestionDifficulty,
  QuestionItem,
  SimuladoAttemptItem,
  SimuladoDifficultyBreakdown,
  SimuladoOlympiadMode,
  SimuladoQuestionReview,
  SimuladoTopicBreakdown,
} from "../../types";

const OLYMPIAD_MODE_LABELS: Record<SimuladoOlympiadMode, string> = {
  misto: "Misto (todas)",
  mandacaru: "Mandacaru",
  canguru: "Canguru",
  obmep: "OBMEP",
  obm: "OBM",
  cactus: "Cactus",
  omif: "OMIF",
  oba: "OBA (Astronomia)",
  enem: "ENEM",
  vestibulares: "Vestibulares",
  concursos: "Concursos",
  geral: "Geral",
};

const VALID_SIMULADO_OLYMPIADS = new Set<string>(
  Object.keys(OLYMPIAD_MODE_LABELS)
);

const DIFFICULTY_LABELS: Record<QuestionDifficulty, string> = {
  facil: "Fácil",
  medio: "Média",
  dificil: "Difícil",
};

const TOPIC_LABELS: Record<string, string> = Object.fromEntries([
  ...MATEMATICA_TOPICOS.map((t) => [t.slug, t.label]),
  ...OBA_TOPICOS.map((t) => [t.slug, t.shortLabel]),
]);

function formatTopicLabel(value: string): string {
  if (TOPIC_LABELS[value]) return TOPIC_LABELS[value];
  return value
    .replace(/[-_]+/g, " ")
    .replace(/^\w/, (ch) => ch.toUpperCase());
}

function formatSeconds(totalSeconds: number): string {
  const clamped = Math.max(0, Math.floor(totalSeconds));
  const hours = Math.floor(clamped / 3600);
  const minutes = Math.floor((clamped % 3600) / 60);
  const seconds = clamped % 60;
  const mm = String(minutes).padStart(2, "0");
  const ss = String(seconds).padStart(2, "0");
  return hours > 0 ? `${hours}:${mm}:${ss}` : `${mm}:${ss}`;
}

function formatDatePtBr(iso: string): string {
  const parsed = Date.parse(iso);
  if (Number.isNaN(parsed)) return "";
  return new Intl.DateTimeFormat("pt-BR", {
    day: "2-digit",
    month: "2-digit",
    year: "numeric",
    hour: "2-digit",
    minute: "2-digit",
  }).format(new Date(parsed));
}

function indexReviewItems(
  review?: SimuladoQuestionReview[]
): Record<string, SimuladoQuestionReview> {
  const map: Record<string, SimuladoQuestionReview> = {};
  for (const item of review || []) {
    if (item.questionId) {
      map[item.questionId] = item;
    }
  }
  return map;
}

function computeLocalAttempt(
  questions: QuestionItem[],
  answersMap: Record<string, string>,
  config: {
    title: string;
    olympiad: SimuladoOlympiadMode;
    difficulty: "todas" | QuestionDifficulty;
    timerEnabled: boolean;
    timeLimitSeconds: number | null;
    elapsedSeconds: number;
  }
): SimuladoAttemptItem {
  const answers = questions.map((q) => {
    const chosen = (answersMap[q._id] || "").trim().toUpperCase();
    const expected = (q.correctOption || "").trim().toUpperCase();
    return {
      questionId: q._id,
      selectedOption: chosen,
      correct: Boolean(chosen && expected && chosen === expected),
      topic: q.topic || "geral",
      difficulty: q.difficulty,
    };
  });

  const totalQuestions = answers.length;
  const correctCount = answers.filter((a) => a.correct).length;
  const accuracyPercent =
    totalQuestions > 0 ? Math.round((correctCount / totalQuestions) * 100) : 0;

  const topicMap = new Map<string, { total: number; correct: number }>();
  const diffMap = new Map<
    QuestionDifficulty,
    { total: number; correct: number }
  >();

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
    .map((difficulty) => {
      const stats = diffMap.get(difficulty)!;
      return {
        difficulty,
        total: stats.total,
        correct: stats.correct,
        accuracyPercent: Math.round((stats.correct / stats.total) * 100),
      };
    });

  return {
    _id: `local-${Date.now()}`,
    title: config.title,
    olympiad: config.olympiad,
    difficulty: config.difficulty,
    questionIds: questions.map((q) => q._id),
    answers,
    totalQuestions,
    correctCount,
    accuracyPercent,
    timerEnabled: config.timerEnabled,
    timeLimitSeconds: config.timerEnabled ? config.timeLimitSeconds : null,
    elapsedSeconds: config.elapsedSeconds,
    byTopic,
    byDifficulty,
    completedAt: new Date().toISOString(),
  };
}

type SimuladoPhase = "setup" | "running" | "result";

export function SimuladosPage() {
  const [searchParams] = useSearchParams();
  const {
    user,
    simuladoHistory: history,
    simuladoHistoryLoading: historyLoading,
    addSimuladoAttempt,
    removeSimuladoAttempt,
  } = useAuth();

  const initialOlympiadRaw = (searchParams.get("olympiad") || "misto")
    .trim()
    .toLowerCase();
  const initialOlympiad: SimuladoOlympiadMode = VALID_SIMULADO_OLYMPIADS.has(
    initialOlympiadRaw
  )
    ? (initialOlympiadRaw as SimuladoOlympiadMode)
    : "misto";

  const initialTopic = (searchParams.get("topic") || "").trim();

  // Setup state
  const [olympiad, setOlympiad] = useState<SimuladoOlympiadMode>(initialOlympiad);
  const [topic, setTopic] = useState<string>(initialTopic);
  const [difficulty, setDifficulty] = useState<"todas" | QuestionDifficulty>("todas");
  const [questionCount, setQuestionCount] = useState<number>(5);
  const [timerEnabled, setTimerEnabled] = useState<boolean>(true);
  const [timeLimitMinutes, setTimeLimitMinutes] = useState<number>(20);

  // Runtime state
  const [phase, setPhase] = useState<SimuladoPhase>("setup");
  const [loading, setLoading] = useState<boolean>(false);
  const [errorMessage, setErrorMessage] = useState<string>("");
  const [activeTitle, setActiveTitle] = useState<string>("");
  const [questions, setQuestions] = useState<QuestionItem[]>([]);
  const [availabilityNote, setAvailabilityNote] = useState<string>("");
  const [currentIndex, setCurrentIndex] = useState<number>(0);
  const [selectedAnswers, setSelectedAnswers] = useState<Record<string, string>>({});
  const [elapsedSeconds, setElapsedSeconds] = useState<number>(0);
  const [paused, setPaused] = useState<boolean>(false);
  const [confirmFinish, setConfirmFinish] = useState<boolean>(false);
  const [submitting, setSubmitting] = useState<boolean>(false);

  // Result state
  const [resultAttempt, setResultAttempt] = useState<SimuladoAttemptItem | null>(null);
  const [reviewByQuestionId, setReviewByQuestionId] = useState<
    Record<string, SimuladoQuestionReview>
  >({});
  const [savedRemotely, setSavedRemotely] = useState<boolean>(false);

  const finishRef = useRef<() => void>(() => {});

  // Keep setup selectors synchronized when URL query params change
  useEffect(() => {
    if (phase !== "setup") return;
    const rawOlympiad = (searchParams.get("olympiad") || "").trim().toLowerCase();
    if (rawOlympiad && VALID_SIMULADO_OLYMPIADS.has(rawOlympiad)) {
      setOlympiad(rawOlympiad as SimuladoOlympiadMode);
    }
    const rawTopic = (searchParams.get("topic") || "").trim();
    if (rawTopic) {
      setTopic(rawTopic);
    }
  }, [searchParams, phase]);

  const timeLimitSeconds = timerEnabled && timeLimitMinutes > 0 ? timeLimitMinutes * 60 : null;
  const remainingSeconds =
    timeLimitSeconds !== null ? Math.max(0, timeLimitSeconds - elapsedSeconds) : null;

  const finalizeSimulado = useCallback(async () => {
    if (submitting || questions.length === 0) return;
    setSubmitting(true);
    setPaused(true);
    setConfirmFinish(false);

    const config = {
      title: activeTitle,
      olympiad,
      difficulty,
      timerEnabled,
      timeLimitSeconds,
      elapsedSeconds,
    };

    const submitPayload = {
      title: activeTitle,
      olympiad,
      difficulty,
      questionIds: questions.map((q) => q._id),
      answers: questions.map((q) => ({
        questionId: q._id,
        selectedOption: selectedAnswers[q._id] || "",
      })),
      timerEnabled,
      timeLimitSeconds,
      elapsedSeconds,
    };

    if (user) {
      try {
        const res = await api.submitSimuladoAttempt(submitPayload);
        setResultAttempt(res.attempt);
        setReviewByQuestionId(indexReviewItems(res.review));
        setSavedRemotely(true);
        addSimuladoAttempt(res.attempt, { localOnly: false });
      } catch {
        const localResult = computeLocalAttempt(questions, selectedAnswers, config);
        addSimuladoAttempt(localResult, { localOnly: true });
        setResultAttempt(localResult);
        setReviewByQuestionId({});
        setSavedRemotely(false);
      }
    } else {
      try {
        const res = await api.gradeSimuladoAttempt(submitPayload);
        addSimuladoAttempt(res.attempt, { localOnly: true });
        setResultAttempt(res.attempt);
        setReviewByQuestionId(indexReviewItems(res.review));
        setSavedRemotely(false);
      } catch {
        const localResult = computeLocalAttempt(questions, selectedAnswers, config);
        addSimuladoAttempt(localResult, { localOnly: true });
        setResultAttempt(localResult);
        setReviewByQuestionId({});
        setSavedRemotely(false);
      }
    }

    setSubmitting(false);
    setPhase("result");
  }, [
    activeTitle,
    addSimuladoAttempt,
    difficulty,
    elapsedSeconds,
    olympiad,
    questions,
    selectedAnswers,
    submitting,
    timeLimitSeconds,
    timerEnabled,
    user,
  ]);

  useEffect(() => {
    finishRef.current = () => {
      void finalizeSimulado();
    };
  }, [finalizeSimulado]);

  // Timer tick during active simulado
  useEffect(() => {
    if (phase !== "running" || paused) return;

    const timerId = window.setInterval(() => {
      setElapsedSeconds((prev) => {
        const next = prev + 1;
        if (timeLimitSeconds !== null && next >= timeLimitSeconds) {
          window.setTimeout(() => finishRef.current(), 0);
          return timeLimitSeconds;
        }
        return next;
      });
    }, 1000);

    return () => {
      window.clearInterval(timerId);
    };
  }, [phase, paused, timeLimitSeconds]);

  const answeredCount = useMemo(
    () =>
      questions.filter((q) => Boolean((selectedAnswers[q._id] || "").trim()))
        .length,
    [questions, selectedAnswers]
  );

  async function handleStartSimulado() {
    setLoading(true);
    setErrorMessage("");
    setAvailabilityNote("");

    const params: Record<string, string> = {
      count: String(questionCount),
      olympiad,
    };
    if (topic) params.topic = topic;
    if (difficulty !== "todas") params.difficulty = difficulty;

    try {
      const res = await api.getSimuladoQuestions(params);
      if (!res.items || res.items.length === 0) {
        setErrorMessage(
          "Nenhuma questão de múltipla escolha publicada foi encontrada para essa combinação. Tente ampliar os filtros."
        );
        setLoading(false);
        return;
      }

      const modeLabel = OLYMPIAD_MODE_LABELS[olympiad];
      const topicPart = topic ? ` · ${formatTopicLabel(topic)}` : "";
      const title = `Simulado ${modeLabel}${topicPart} (${res.items.length} ${
        res.items.length === 1 ? "questão" : "questões"
      })`;

      if (res.items.length < questionCount) {
        setAvailabilityNote(
          `Encontramos ${res.items.length} ${
            res.items.length === 1 ? "questão disponível" : "questões disponíveis"
          } com esses filtros.`
        );
      }

      setActiveTitle(title);
      setQuestions(res.items);
      setCurrentIndex(0);
      setSelectedAnswers({});
      setElapsedSeconds(0);
      setPaused(false);
      setConfirmFinish(false);
      setResultAttempt(null);
      setReviewByQuestionId({});
      setPhase("running");
    } catch (err) {
      setErrorMessage(
        err instanceof Error
          ? err.message
          : "Não foi possível carregar o banco de questões para montar o simulado."
      );
    } finally {
      setLoading(false);
    }
  }

  function handleSelectOption(questionId: string, optionLabel: string) {
    if (paused) return;
    setSelectedAnswers((prev) => ({ ...prev, [questionId]: optionLabel }));
  }

  async function handleDeleteAttempt(id: string) {
    if (user && !id.startsWith("local-")) {
      try {
        await api.deleteSimuladoAttempt(id);
        removeSimuladoAttempt(id);
      } catch {
        // keep list intact on failure
      }
      return;
    }

    removeSimuladoAttempt(id);
  }

  function handleRestartSetup() {
    setPhase("setup");
    setQuestions([]);
    setSelectedAnswers({});
    setElapsedSeconds(0);
    setPaused(false);
    setConfirmFinish(false);
    setResultAttempt(null);
    setReviewByQuestionId({});
    setAvailabilityNote("");
  }

  const currentQuestion = questions[currentIndex];

  return (
    <section
      className="view active editorial-section"
      aria-labelledby="simulados-title"
    >
      <Breadcrumb
        items={[
          { label: "Início", to: "/" },
          { label: "Atividades", to: "/atividades" },
          { label: "Simulados" },
        ]}
      />

      <header className="page-intro">
        <span className="origin-badge origin-author">
          Exclusivo banco autoral · nenhuma questão oficial é copiada nos simulados
        </span>
        <h1 id="simulados-title">Simulados Cronometrados</h1>
        <p>
          Todos os simulados são montados exclusivamente com questões autorais
          de múltipla escolha do PreparOlímpia, com cronômetro, diagnóstico por
          tema/dificuldade e soluções comentadas.
        </p>
      </header>

      {phase === "setup" && (
        <div className="simulado-setup-layout">
          <div className="simulado-config-panel">
            <h2 className="section-heading">Montar simulado</h2>

            <div className="simulado-form-grid">
              <div className="form-field">
                <label htmlFor="simulado-olympiad">Olimpíada / Modo</label>
                <select
                  id="simulado-olympiad"
                  value={olympiad}
                  onChange={(e) =>
                    setOlympiad(e.target.value as SimuladoOlympiadMode)
                  }
                >
                  {Object.entries(OLYMPIAD_MODE_LABELS).map(([val, label]) => (
                    <option key={val} value={val}>
                      {label}
                    </option>
                  ))}
                </select>
              </div>

              <div className="form-field">
                <label htmlFor="simulado-topic">Tema</label>
                <select
                  id="simulado-topic"
                  value={topic}
                  onChange={(e) => setTopic(e.target.value)}
                >
                  <option value="">Todos os temas</option>
                  <optgroup label="Matemática">
                    {MATEMATICA_TOPICOS.map((t) => (
                      <option key={t.slug} value={t.slug}>
                        {t.label}
                      </option>
                    ))}
                  </optgroup>
                  <optgroup label="Astronomia e Astronáutica (OBA)">
                    {OBA_TOPICOS.map((t) => (
                      <option key={t.slug} value={t.slug}>
                        {t.shortLabel}
                      </option>
                    ))}
                  </optgroup>
                </select>
              </div>

              <div className="form-field">
                <label htmlFor="simulado-difficulty">Dificuldade</label>
                <select
                  id="simulado-difficulty"
                  value={difficulty}
                  onChange={(e) =>
                    setDifficulty(
                      e.target.value as "todas" | QuestionDifficulty
                    )
                  }
                >
                  <option value="todas">Todas</option>
                  <option value="facil">Fácil</option>
                  <option value="medio">Média</option>
                  <option value="dificil">Difícil</option>
                </select>
              </div>

              <div className="form-field">
                <label htmlFor="simulado-count">Quantidade de questões</label>
                <select
                  id="simulado-count"
                  value={String(questionCount)}
                  onChange={(e) => setQuestionCount(Number(e.target.value))}
                >
                  <option value="3">3 questões (rápido)</option>
                  <option value="5">5 questões</option>
                  <option value="8">8 questões</option>
                  <option value="10">10 questões</option>
                  <option value="15">15 questões</option>
                </select>
              </div>
            </div>

            <div className="simulado-timer-config">
              <label className="simulado-timer-checkbox">
                <input
                  type="checkbox"
                  checked={timerEnabled}
                  onChange={(e) => setTimerEnabled(e.target.checked)}
                />
                <span>Usar cronômetro regressivo</span>
              </label>

              {timerEnabled && (
                <div className="form-field simulado-limit-field">
                  <label htmlFor="simulado-limit">Tempo limite</label>
                  <select
                    id="simulado-limit"
                    value={String(timeLimitMinutes)}
                    onChange={(e) =>
                      setTimeLimitMinutes(Number(e.target.value))
                    }
                  >
                    <option value="10">10 minutos</option>
                    <option value="20">20 minutos</option>
                    <option value="30">30 minutos</option>
                    <option value="45">45 minutos</option>
                    <option value="60">60 minutos</option>
                  </select>
                </div>
              )}
            </div>

            {errorMessage && (
              <div className="state-band simulado-error-band" role="alert">
                <p>{errorMessage}</p>
              </div>
            )}

            <div className="simulado-start-actions">
              <button
                type="button"
                className="btn-gold"
                disabled={loading}
                onClick={handleStartSimulado}
              >
                <LuPlay className="inline-icon" aria-hidden="true" />
                <span>{loading ? "Montando simulado..." : "Iniciar simulado"}</span>
              </button>
              <Link
                to="/atividades/matematica/mistos"
                className="btn-exam-secondary"
              >
                Ir para o banco livre
              </Link>
            </div>
          </div>

          <section
            className="simulado-history-section"
            aria-labelledby="simulado-history-heading"
          >
            <div className="topic-videos-header">
              <div>
                <h2 id="simulado-history-heading" className="section-heading">
                  Histórico de tentativas
                </h2>
                <p className="topic-videos-lead">
                  {user
                    ? "Tentativas sincronizadas na sua conta."
                    : "Salvo neste navegador. Entre na sua conta para sincronizar."}
                </p>
              </div>
            </div>

            {historyLoading && <p className="topic-videos-note">Carregando histórico...</p>}

            {!historyLoading && history.length === 0 && (
              <p className="topic-videos-note">
                Você ainda não concluiu nenhum simulado. Monte o primeiro acima
                para registrar sua evolução.
              </p>
            )}

            {!historyLoading && history.length > 0 && (
              <ul className="simulado-history-list">
                {history.map((item) => (
                  <li key={item._id} className="simulado-history-row">
                    <div className="simulado-history-info">
                      <strong>{item.title}</strong>
                      <span className="simulado-history-meta tabular-num">
                        {formatDatePtBr(item.completedAt)} ·{" "}
                        {formatSeconds(item.elapsedSeconds)}
                      </span>
                    </div>
                    <div className="simulado-history-right">
                      <span className="simulado-score-pill tabular-num">
                        {item.correctCount}/{item.totalQuestions} ·{" "}
                        {item.accuracyPercent}%
                      </span>
                      <button
                        type="button"
                        className="btn-history-delete"
                        aria-label={`Remover tentativa ${item.title}`}
                        onClick={() => handleDeleteAttempt(item._id)}
                      >
                        <LuTrash2 className="inline-icon" aria-hidden="true" />
                      </button>
                    </div>
                  </li>
                ))}
              </ul>
            )}
          </section>
        </div>
      )}

      {phase === "running" && currentQuestion && (
        <div className="simulado-runner">
          <div
            className="simulado-hud"
            role="region"
            aria-label="Status e cronômetro do simulado"
          >
            <div className="simulado-hud-left">
              <strong className="simulado-hud-title">{activeTitle}</strong>
              <span className="simulado-hud-progress tabular-num">
                Questão {currentIndex + 1} de {questions.length} ·{" "}
                {answeredCount} respondida{answeredCount === 1 ? "" : "s"}
              </span>
            </div>

            <div className="simulado-hud-right">
              <div
                className={`simulado-timer-readout tabular-num${
                  remainingSeconds !== null && remainingSeconds <= 60
                    ? " is-urgent"
                    : ""
                }`}
                aria-live="off"
                data-testid="simulado-timer"
              >
                <LuClock className="inline-icon" aria-hidden="true" />
                <span>
                  {remainingSeconds !== null
                    ? formatSeconds(remainingSeconds)
                    : formatSeconds(elapsedSeconds)}
                </span>
              </div>

              <button
                type="button"
                className="btn-exam-secondary"
                onClick={() => setPaused((p) => !p)}
              >
                {paused ? (
                  <LuPlay className="inline-icon" aria-hidden="true" />
                ) : (
                  <LuPause className="inline-icon" aria-hidden="true" />
                )}
                <span>{paused ? "Retomar" : "Pausar"}</span>
              </button>

              <button
                type="button"
                className="btn-exam-primary"
                onClick={() => setConfirmFinish(true)}
              >
                <LuSquare className="inline-icon" aria-hidden="true" />
                <span>Encerrar</span>
              </button>
            </div>
          </div>

          {availabilityNote && (
            <p className="simulado-availability-note">{availabilityNote}</p>
          )}

          {paused && (
            <div className="state-band simulado-pause-band" role="status">
              <h2 className="state-heading">Simulado pausado</h2>
              <p>O cronômetro está parado. Clique em retomar quando estiver pronto.</p>
              <div className="state-actions">
                <button
                  type="button"
                  className="btn-gold"
                  onClick={() => setPaused(false)}
                >
                  <LuPlay className="inline-icon" aria-hidden="true" />
                  <span>Retomar simulado</span>
                </button>
              </div>
            </div>
          )}

          {confirmFinish && (
            <div className="state-band simulado-confirm-band" role="dialog" aria-label="Confirmar envio do simulado">
              <h2 className="state-heading">Enviar e encerrar simulado?</h2>
              <p>
                Você respondeu {answeredCount} de {questions.length} questões.
                Ao enviar, verá seu desempenho por tema e dificuldade e as
                soluções comentadas.
              </p>
              <div className="state-actions">
                <button
                  type="button"
                  className="btn-gold"
                  disabled={submitting}
                  onClick={() => void finalizeSimulado()}
                >
                  <LuCheck className="inline-icon" aria-hidden="true" />
                  <span>{submitting ? "Enviando..." : "Confirmar envio"}</span>
                </button>
                <button
                  type="button"
                  className="btn-exam-secondary"
                  onClick={() => setConfirmFinish(false)}
                >
                  Continuar respondendo
                </button>
              </div>
            </div>
          )}

          <nav
            className="simulado-nav-dots"
            aria-label="Navegar entre questões do simulado"
          >
            {questions.map((q, idx) => {
              const isAnswered = Boolean((selectedAnswers[q._id] || "").trim());
              return (
                <button
                  key={q._id}
                  type="button"
                  className={`simulado-dot${idx === currentIndex ? " is-current" : ""}${
                    isAnswered ? " is-answered" : ""
                  }`}
                  aria-label={`Ir para questão ${idx + 1}${isAnswered ? " (respondida)" : ""}`}
                  aria-current={idx === currentIndex ? "step" : undefined}
                  onClick={() => setCurrentIndex(idx)}
                >
                  {idx + 1}
                </button>
              );
            })}
          </nav>

          <article
            className={`question-card-editorial${paused ? " is-paused-blur" : ""}`}
          >
            <div className="question-card-top">
              <div className="question-meta">
                <span className="question-olympiad-tag">
                  {OLYMPIAD_MODE_LABELS[
                    currentQuestion.olympiad as SimuladoOlympiadMode
                  ] || currentQuestion.olympiad.toUpperCase()}
                </span>
                <span className="meta-tag">{currentQuestion.level}</span>
                <span className="meta-tag">
                  {formatTopicLabel(currentQuestion.topic)}
                </span>
                <span className={`difficulty-tag diff-${currentQuestion.difficulty}`}>
                  {DIFFICULTY_LABELS[currentQuestion.difficulty]}
                </span>
              </div>
            </div>

            <h2 className="question-title">
              {currentIndex + 1}. <MathText inline text={currentQuestion.title} />
            </h2>

            <MathText
              text={currentQuestion.statement}
              className="question-statement"
            />

            {currentQuestion.figure?.url && (
              <figure className="question-figure">
                <img
                  src={currentQuestion.figure.url}
                  alt={currentQuestion.figure.alt}
                  loading="lazy"
                  decoding="async"
                />
                {currentQuestion.figure.caption && (
                  <figcaption>{currentQuestion.figure.caption}</figcaption>
                )}
              </figure>
            )}

            <fieldset className="question-options-fieldset">
              <legend className="sr-only">
                Alternativas para {currentQuestion.title}
              </legend>
              <div className="question-options-grid">
                {currentQuestion.options.map((opt) => {
                  const isSelected =
                    (selectedAnswers[currentQuestion._id] || "") === opt.label;
                  return (
                    <label
                      key={opt.label}
                      className={`question-option-item${
                        isSelected ? " is-selected" : ""
                      }`}
                    >
                      <input
                        type="radio"
                        name={`simulado-q-${currentQuestion._id}`}
                        value={opt.label}
                        checked={isSelected}
                        disabled={paused}
                        onChange={() =>
                          handleSelectOption(currentQuestion._id, opt.label)
                        }
                        className="question-option-input"
                      />
                      <span className="question-option-letter">{opt.label}</span>
                      <span className="question-option-text">
                        <MathText inline text={opt.text} />
                      </span>
                    </label>
                  );
                })}
              </div>
            </fieldset>

            <div className="simulado-step-nav">
              <button
                type="button"
                className="btn-pagination"
                disabled={currentIndex === 0}
                onClick={() => setCurrentIndex((i) => Math.max(0, i - 1))}
              >
                <LuChevronLeft className="inline-icon" aria-hidden="true" />
                <span>Anterior</span>
              </button>

              {currentIndex < questions.length - 1 ? (
                <button
                  type="button"
                  className="btn-exam-primary"
                  onClick={() =>
                    setCurrentIndex((i) =>
                      Math.min(questions.length - 1, i + 1)
                    )
                  }
                >
                  <span>Próxima</span>
                  <LuChevronRight className="inline-icon" aria-hidden="true" />
                </button>
              ) : (
                <button
                  type="button"
                  className="btn-gold"
                  onClick={() => setConfirmFinish(true)}
                >
                  <LuCheck className="inline-icon" aria-hidden="true" />
                  <span>Finalizar simulado</span>
                </button>
              )}
            </div>
          </article>
        </div>
      )}

      {phase === "result" && resultAttempt && (
        <div className="simulado-result">
          <div className="simulado-summary-band">
            <div>
              <h2 className="simulado-result-title">{resultAttempt.title}</h2>
              <p className="progress-sync-note">
                {savedRemotely
                  ? "Resultado salvo na sua conta."
                  : user
                    ? "Salvo localmente neste navegador."
                    : "Salvo localmente neste navegador. Entre na sua conta para sincronizar."}
              </p>
            </div>

            <div className="simulado-metrics-grid tabular-num">
              <div className="progress-metric">
                <span className="progress-metric-label">Acertos</span>
                <strong
                  className="progress-metric-value"
                  data-testid="simulado-result-score"
                >
                  {resultAttempt.correctCount}/{resultAttempt.totalQuestions}
                </strong>
              </div>
              <div className="progress-metric">
                <span className="progress-metric-label">Aproveitamento</span>
                <strong
                  className="progress-metric-value"
                  data-testid="simulado-result-accuracy"
                >
                  {resultAttempt.accuracyPercent}%
                </strong>
              </div>
              <div className="progress-metric">
                <span className="progress-metric-label">Tempo</span>
                <strong className="progress-metric-value">
                  {formatSeconds(resultAttempt.elapsedSeconds)}
                </strong>
              </div>
            </div>
          </div>

          <div className="simulado-breakdown-grid">
            <section className="simulado-breakdown-block">
              <h3 className="topic-guide-subheading">Desempenho por tema</h3>
              <ul className="simulado-bars-list">
                {resultAttempt.byTopic.map((row) => (
                  <li key={row.topic} className="simulado-bar-row">
                    <div className="simulado-bar-top tabular-num">
                      <span>{formatTopicLabel(row.topic)}</span>
                      <strong>
                        {row.correct}/{row.total} ({row.accuracyPercent}%)
                      </strong>
                    </div>
                    <div className="simulado-bar-track" aria-hidden="true">
                      <div
                        className="simulado-bar-fill"
                        style={{ width: `${row.accuracyPercent}%` }}
                      />
                    </div>
                  </li>
                ))}
              </ul>
            </section>

            <section className="simulado-breakdown-block">
              <h3 className="topic-guide-subheading">
                Desempenho por dificuldade
              </h3>
              <ul className="simulado-bars-list">
                {resultAttempt.byDifficulty.map((row) => (
                  <li key={row.difficulty} className="simulado-bar-row">
                    <div className="simulado-bar-top tabular-num">
                      <span>{DIFFICULTY_LABELS[row.difficulty]}</span>
                      <strong>
                        {row.correct}/{row.total} ({row.accuracyPercent}%)
                      </strong>
                    </div>
                    <div className="simulado-bar-track" aria-hidden="true">
                      <div
                        className="simulado-bar-fill"
                        style={{ width: `${row.accuracyPercent}%` }}
                      />
                    </div>
                  </li>
                ))}
              </ul>
            </section>
          </div>

          <div className="simulado-review-actions">
            <button
              type="button"
              className="btn-gold"
              onClick={handleRestartSetup}
            >
              <LuRotateCcw className="inline-icon" aria-hidden="true" />
              <span>Montar novo simulado</span>
            </button>
            <Link
              to="/atividades/matematica/mistos"
              className="btn-exam-secondary"
            >
              Revisar no banco de questões
            </Link>
          </div>

          <section
            className="simulado-review-section"
            aria-labelledby="simulado-review-heading"
          >
            <h2 id="simulado-review-heading" className="section-heading">
              Revisão comentada
            </h2>

            <div className="question-list">
              {questions.map((q, idx) => {
                const ans = resultAttempt.answers.find(
                  (a) => a.questionId === q._id
                );
                const rev = reviewByQuestionId[q._id];
                const chosen = ans?.selectedOption || "";
                const isCorrect = Boolean(ans?.correct);
                const correctOpt = (
                  rev?.correctOption ||
                  q.correctOption ||
                  ""
                )
                  .trim()
                  .toUpperCase();
                const solutionText = rev?.authorSolution ?? q.authorSolution ?? "";

                return (
                  <article
                    key={q._id}
                    className={`question-card-editorial ${
                      isCorrect ? "is-resolved-correct" : "is-resolved-wrong"
                    }`}
                  >
                    <div className="question-card-top">
                      <div className="question-meta">
                        <span className="meta-tag">{formatTopicLabel(q.topic)}</span>
                        <span className={`difficulty-tag diff-${q.difficulty}`}>
                          {DIFFICULTY_LABELS[q.difficulty]}
                        </span>
                      </div>
                      <span
                        className={`question-status-pill ${
                          isCorrect ? "is-correct" : "is-wrong"
                        }`}
                      >
                        {isCorrect ? (
                          <LuCheck className="inline-icon" aria-hidden="true" />
                        ) : (
                          <LuX className="inline-icon" aria-hidden="true" />
                        )}
                        <span>
                          {isCorrect
                            ? "Acertou"
                            : chosen
                              ? "Errou"
                              : "Em branco"}
                        </span>
                      </span>
                    </div>

                    <h3 className="question-title">
                      {idx + 1}. <MathText inline text={q.title} />
                    </h3>
                    <MathText text={q.statement} className="question-statement" />

                    <p className="simulado-review-key">
                      Sua resposta:{" "}
                      <strong>{chosen || "Não respondida"}</strong> · Gabarito:{" "}
                      <strong>{correctOpt || "Indisponível"}</strong>
                    </p>

                    {solutionText && (
                      <div className="question-callout solution-callout">
                        <div className="question-callout-title">
                          <LuBookOpenCheck
                            className="inline-icon"
                            aria-hidden="true"
                          />
                          <span>Solução comentada</span>
                        </div>
                        <MathText text={solutionText} />
                      </div>
                    )}

                    <div className="question-card-footer">
                      <p className="question-source">{q.sourceNote}</p>
                      <Link
                        to={`/contato?${new URLSearchParams({
                          subject: "erro-questao",
                          context: `Simulado · Questão: ${q.title} (ID: ${q._id})`,
                        }).toString()}`}
                        className="btn-report-subtle"
                      >
                        <LuFlag className="inline-icon" aria-hidden="true" />
                        <span>Relatar erro</span>
                      </Link>
                    </div>
                  </article>
                );
              })}
            </div>
          </section>
        </div>
      )}

      <div className="back-wrap">
        <Link to="/atividades" className="btn-back">
          <LuArrowLeft className="inline-icon" aria-hidden="true" />
          <span>Voltar para Atividades</span>
        </Link>
      </div>
    </section>
  );
}
