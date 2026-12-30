import { useEffect, useMemo, useState, type ReactNode } from "react";
import {
  LuArrowLeft,
  LuCheck,
  LuChevronDown,
  LuChevronUp,
  LuClock,
  LuFilterX,
  LuFlag,
  LuLightbulb,
  LuRotateCcw,
  LuBookOpenCheck,
  LuX,
} from "react-icons/lu";
import { Link, useSearchParams } from "react-router-dom";
import { ListSearchBar } from "../components/common/ListSearchBar";
import { LoadMoreFooter } from "../components/common/LoadMoreFooter";
import { MathText } from "../components/common/MathText";
import { Breadcrumb } from "../components/layout/Breadcrumb";
import { MATEMATICA_TOPICOS, OBA_TOPICOS } from "../config/navigation";
import { useAuth } from "../context/AuthContext";
import { api } from "../lib/api";
import { useUrlSearchQuery } from "../lib/useUrlSearchQuery";
import type { QuestionDifficulty, QuestionItem } from "../types";

const PAGE_LIMIT = 10;
const LOCAL_DRAFTS_KEY = "preparolimpia_question_drafts_v1";
const MAX_DRAFT_LENGTH = 5000;

const OLYMPIAD_LABELS: Record<string, string> = {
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

const DEFAULT_OLYMPIADS = [
  "mandacaru",
  "canguru",
  "obmep",
  "obm",
  "cactus",
  "omif",
  "oba",
  "enem",
  "vestibulares",
  "concursos",
  "geral",
];
const DEFAULT_LEVELS = ["Nível 1", "Nível 2", "Nível 3", "Nível 4", "Ensino Médio", "Concursos"];

export interface QuestionsFilterOption {
  value: string;
  label: string;
}

export interface QuestionsPageProps {
  lockedOlympiad?: "enem" | "vestibulares" | "concursos";
  breadcrumbLabel?: string;
  title?: string;
  description?: string;
  simuladoTo?: string;
  simuladoLabel?: string;
  competencyOptions?: QuestionsFilterOption[];
  subtopicOptions?: QuestionsFilterOption[];
  subtopicLabel?: string;
  hideLevelFilter?: boolean;
  hideTopicFilter?: boolean;
  headerBand?: ReactNode;
  bottomBand?: ReactNode;
  errorFallbackLinks?: ReactNode;
}

const SUBTOPIC_DISPLAY_LABELS: Record<string, string> = {
  interpretacao: "Interpretação e proporção",
  funcoes: "Funções",
  estatistica: "Estatística",
  geometria: "Geometria",
  probabilidade: "Probabilidade",
  progressoes: "Progressões (PA/PG)",
  combinatoria: "Combinatória",
  porcentagem: "Porcentagem",
  "regra-de-tres": "Regra de três",
  juros: "Juros",
  logica: "Raciocínio lógico",
};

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

function loadDrafts(): Record<string, string> {
  try {
    const raw = localStorage.getItem(LOCAL_DRAFTS_KEY);
    if (!raw) return {};
    const parsed: unknown = JSON.parse(raw);
    if (!parsed || typeof parsed !== "object" || Array.isArray(parsed)) return {};
    const result: Record<string, string> = {};
    for (const [key, value] of Object.entries(parsed)) {
      if (typeof value === "string") {
        result[key] = value.slice(0, MAX_DRAFT_LENGTH);
      }
    }
    return result;
  } catch {
    return {};
  }
}

function saveDrafts(drafts: Record<string, string>): void {
  try {
    localStorage.setItem(LOCAL_DRAFTS_KEY, JSON.stringify(drafts));
  } catch {
    // ignore storage quota errors
  }
}

function normalizeOptionLabel(value: string | undefined): string {
  return (value || "").trim().toUpperCase();
}

export function QuestionsPage({
  lockedOlympiad,
  breadcrumbLabel = "Por conteúdos (autorais)",
  title = "Questões Autorais por Conteúdo",
  description = "Questões inéditas criadas pelo PreparOlímpia — separadas das provas oficiais — com correção imediata, dicas, solução comentada e base para os simulados.",
  simuladoTo = "/atividades/simulados",
  simuladoLabel = "Montar simulado autoral",
  competencyOptions,
  subtopicOptions,
  subtopicLabel = "Assunto",
  hideLevelFilter = false,
  hideTopicFilter = false,
  headerBand,
  bottomBand,
  errorFallbackLinks,
}: QuestionsPageProps = {}) {
  const [searchParams, setSearchParams] = useSearchParams();
  const {
    user,
    questionProgress,
    progressSyncStatus,
    recordQuestionProgress,
    getQuestionProgress,
    clearQuestionProgress,
  } = useAuth();

  const olympiad =
    lockedOlympiad || (searchParams.get("olympiad") || "").trim().toLowerCase();
  const topic = (searchParams.get("topic") || "").trim();
  const subtopic = (searchParams.get("subtopic") || "").trim().toLowerCase();
  const competency = (searchParams.get("competency") || "").trim().toUpperCase();
  const level = (searchParams.get("level") || "").trim();
  const difficulty = (searchParams.get("difficulty") || "").trim().toLowerCase();
  const {
    query: searchQuery,
    inputValue: searchInput,
    onInputChange: handleSearchChange,
    resetSearch,
  } = useUrlSearchQuery(searchParams, setSearchParams);

  const [items, setItems] = useState<QuestionItem[]>([]);
  const [total, setTotal] = useState(0);
  const [loadedPage, setLoadedPage] = useState(1);
  const [hasMore, setHasMore] = useState(false);
  const [loadingMore, setLoadingMore] = useState(false);
  const [availableFilters, setAvailableFilters] = useState<{
    olympiads: string[];
    topics: string[];
    subtopics?: string[];
    competencies?: string[];
    levels: string[];
    difficulties: string[];
  }>({
    olympiads: [],
    topics: [],
    subtopics: [],
    competencies: [],
    levels: [],
    difficulties: [],
  });
  const [status, setStatus] = useState<"loading" | "ready" | "error">("loading");
  const [errorMessage, setErrorMessage] = useState("");

  // Estado interativo por questão
  const [pendingSelections, setPendingSelections] = useState<Record<string, string>>({});
  const [retryingIds, setRetryingIds] = useState<Record<string, boolean>>({});
  const [openHints, setOpenHints] = useState<Record<string, boolean>>({});
  const [openSolutions, setOpenSolutions] = useState<Record<string, boolean>>({});
  const [drafts, setDrafts] = useState<Record<string, string>>(loadDrafts);
  const [confirmClearProgress, setConfirmClearProgress] = useState(false);

  useEffect(() => {
    let cancelled = false;
    setStatus("loading");
    setLoadingMore(false);
    setLoadedPage(1);
    setErrorMessage("");

    const params: Record<string, string> = {
      page: "1",
      limit: String(PAGE_LIMIT),
    };
    if (olympiad) params.olympiad = olympiad;
    if (topic) params.topic = topic;
    if (subtopic) params.subtopic = subtopic;
    if (competency) params.competency = competency;
    if (level) params.level = level;
    if (difficulty) params.difficulty = difficulty;
    if (searchQuery) params.q = searchQuery;

    api
      .getQuestions(params)
      .then((res) => {
        if (cancelled) return;
        setItems(res.items);
        setTotal(res.total);
        const computedHasMore =
          typeof res.hasMore === "boolean"
            ? res.hasMore
            : res.items.length < res.total;
        setHasMore(computedHasMore);
        if (res.filters) {
          setAvailableFilters(res.filters);
        }
        setStatus("ready");
      })
      .catch((err) => {
        if (cancelled) return;
        setErrorMessage(
          err instanceof Error
            ? err.message
            : "Banco de questões indisponível no momento."
        );
        setStatus("error");
      });

    return () => {
      cancelled = true;
    };
  }, [olympiad, topic, subtopic, competency, level, difficulty, searchQuery]);

  async function handleLoadMore() {
    if (loadingMore || !hasMore || items.length >= total) return;
    const nextPage = loadedPage + 1;
    setLoadingMore(true);
    try {
      const params: Record<string, string> = {
        page: String(nextPage),
        limit: String(PAGE_LIMIT),
      };
      if (olympiad) params.olympiad = olympiad;
      if (topic) params.topic = topic;
      if (subtopic) params.subtopic = subtopic;
      if (competency) params.competency = competency;
      if (level) params.level = level;
      if (difficulty) params.difficulty = difficulty;
      if (searchQuery) params.q = searchQuery;

      const res = await api.getQuestions(params);
      let nextLength = items.length;
      setItems((prev) => {
        const seen = new Set(prev.map((q) => q._id));
        const appended = res.items.filter((q) => !seen.has(q._id));
        nextLength = prev.length + appended.length;
        return [...prev, ...appended];
      });
      setTotal(res.total);
      setLoadedPage(nextPage);
      const computedHasMore =
        typeof res.hasMore === "boolean" ? res.hasMore : nextLength < res.total;
      setHasMore(computedHasMore && res.items.length > 0);
    } catch (err) {
      setErrorMessage(
        err instanceof Error
          ? err.message
          : "Não foi possível carregar mais questões."
      );
    } finally {
      setLoadingMore(false);
    }
  }

  const olympiadOptions = useMemo(() => {
    const set = new Set([...DEFAULT_OLYMPIADS, ...availableFilters.olympiads]);
    if (olympiad) set.add(olympiad);
    return Array.from(set);
  }, [availableFilters.olympiads, olympiad]);

  const topicOptions = useMemo(() => {
    const baseSlugs = MATEMATICA_TOPICOS.map((t) => t.slug);
    const set = new Set([...baseSlugs, ...availableFilters.topics]);
    if (topic) set.add(topic);
    return Array.from(set);
  }, [availableFilters.topics, topic]);

  const levelOptions = useMemo(() => {
    const base =
      availableFilters.levels.length > 0 ? availableFilters.levels : DEFAULT_LEVELS;
    const set = new Set(base);
    if (level) set.add(level);
    return Array.from(set).sort((a, b) =>
      a.localeCompare(b, "pt-BR", { numeric: true })
    );
  }, [availableFilters.levels, level]);

  const progressSummary = useMemo(() => {
    const resolved = questionProgress.length;
    const correct = questionProgress.filter((entry) => entry.correct).length;
    const accuracy = resolved > 0 ? Math.round((correct / resolved) * 100) : 0;
    return { resolved, correct, accuracy };
  }, [questionProgress]);

  const hasFilters = Boolean(
    (!lockedOlympiad && olympiad) ||
      topic ||
      subtopic ||
      competency ||
      level ||
      difficulty ||
      searchQuery
  );

  function updateFilter(
    key: "olympiad" | "topic" | "subtopic" | "competency" | "level" | "difficulty",
    value: string
  ) {
    const next = new URLSearchParams(searchParams);
    if (value) {
      next.set(key, value);
    } else {
      next.delete(key);
    }
    next.delete("page");
    setSearchParams(next, { replace: true });
  }

  function clearFilters() {
    resetSearch();
    setSearchParams({}, { replace: true });
  }

  function handleSelectOption(questionId: string, optionLabel: string) {
    setPendingSelections((prev) => ({ ...prev, [questionId]: optionLabel }));
  }

  function handleConfirmChoice(question: QuestionItem) {
    const chosen = pendingSelections[question._id];
    if (!chosen) return;
    const correctLabel = normalizeOptionLabel(question.correctOption);
    if (!correctLabel) return;

    const isCorrect = normalizeOptionLabel(chosen) === correctLabel;
    setRetryingIds((prev) => {
      if (!prev[question._id]) return prev;
      const copy = { ...prev };
      delete copy[question._id];
      return copy;
    });
    recordQuestionProgress({
      questionId: question._id,
      selectedOption: chosen,
      correct: isCorrect,
      selfAssessed: false,
    });
  }

  function handleRetry(questionId: string) {
    setRetryingIds((prev) => ({ ...prev, [questionId]: true }));
    setPendingSelections((prev) => {
      const copy = { ...prev };
      delete copy[questionId];
      return copy;
    });
  }

  function handleSelfAssess(questionId: string, correct: boolean) {
    recordQuestionProgress({
      questionId,
      correct,
      selfAssessed: true,
    });
  }

  function toggleHint(questionId: string) {
    setOpenHints((prev) => ({ ...prev, [questionId]: !prev[questionId] }));
  }

  function toggleSolution(questionId: string) {
    setOpenSolutions((prev) => ({ ...prev, [questionId]: !prev[questionId] }));
  }

  function handleDraftChange(questionId: string, value: string) {
    const clipped = value.slice(0, MAX_DRAFT_LENGTH);
    setDrafts((prev) => {
      const next = { ...prev };
      if (clipped.trim().length === 0) {
        delete next[questionId];
      } else {
        next[questionId] = clipped;
      }
      saveDrafts(next);
      return next;
    });
  }

  function handleConfirmClearProgress() {
    clearQuestionProgress();
    setRetryingIds({});
    setPendingSelections({});
    setConfirmClearProgress(false);
  }

  return (
    <section
      className="view active editorial-section"
      aria-labelledby="questoes-title"
    >
      <Breadcrumb
        items={
          lockedOlympiad
            ? [
                { label: "Início", to: "/" },
                { label: "Atividades", to: "/atividades" },
                { label: "Matemática", to: "/atividades/matematica" },
                { label: breadcrumbLabel },
              ]
            : [
                { label: "Início", to: "/" },
                { label: "Atividades", to: "/atividades" },
                { label: "Matemática", to: "/atividades/matematica" },
                { label: "Questões autorais", to: "/atividades/matematica/autorais" },
                { label: breadcrumbLabel },
              ]
        }
      />

      <header className="page-intro page-intro-split">
        <div>
          <span className="origin-badge origin-author">
            Questões autorais · inéditas do PreparOlímpia (separadas das oficiais)
          </span>
          <h1 id="questoes-title">{title}</h1>
          <p>{description}</p>
        </div>
        {simuladoTo && (
          <Link to={simuladoTo} className="btn-outline-light portal-direct-link">
            <LuClock className="inline-icon" aria-hidden="true" />
            <span>{simuladoLabel}</span>
          </Link>
        )}
      </header>

      {headerBand}

      <div
        className="question-progress-strip"
        role="region"
        aria-label="Resumo do seu progresso"
      >
        <div className="progress-metrics tabular-num">
          <div className="progress-metric">
            <span className="progress-metric-label">Resolvidas</span>
            <strong className="progress-metric-value" data-testid="progress-resolved">
              {progressSummary.resolved}
            </strong>
          </div>
          <div className="progress-metric">
            <span className="progress-metric-label">Acertos</span>
            <strong className="progress-metric-value" data-testid="progress-correct">
              {progressSummary.correct}
            </strong>
          </div>
          {progressSummary.resolved > 0 && (
            <div className="progress-metric">
              <span className="progress-metric-label">Aproveitamento</span>
              <strong className="progress-metric-value">
                {progressSummary.accuracy}%
              </strong>
            </div>
          )}
        </div>

        <div className="progress-strip-meta">
          <span className="progress-sync-note">
            {user ? (
              progressSyncStatus === "saving" ? (
                "Salvando progresso na conta..."
              ) : progressSyncStatus === "error" ? (
                "Falha ao sincronizar; salvo neste navegador."
              ) : (
                "Progresso sincronizado na sua conta."
              )
            ) : (
              <>
                Salvo neste navegador.{" "}
                <Link to="/entrar" className="legal-inline-link">
                  Entrar para sincronizar
                </Link>
              </>
            )}
          </span>

          {progressSummary.resolved > 0 && !confirmClearProgress && (
            <button
              type="button"
              className="btn-progress-reset"
              onClick={() => setConfirmClearProgress(true)}
            >
              Limpar progresso
            </button>
          )}

          {confirmClearProgress && (
            <div className="progress-confirm-group">
              <button
                type="button"
                className="btn-progress-reset danger"
                onClick={handleConfirmClearProgress}
              >
                Confirmar limpeza
              </button>
              <button
                type="button"
                className="btn-progress-reset"
                onClick={() => setConfirmClearProgress(false)}
              >
                Cancelar
              </button>
            </div>
          )}
        </div>
      </div>

      <ListSearchBar
        id="author-questions-search"
        label="Pesquisar questões"
        placeholder="Pesquisar por título, enunciado, assunto, olimpíada, nível ou dificuldade..."
        value={searchInput}
        onChange={handleSearchChange}
        ariaLabel="Pesquisar no banco de questões"
      />

      <div
        className={`editorial-filter-bar ${
          !lockedOlympiad && !hideTopicFilter && !hideLevelFilter ? "cols-4" : "cols-3"
        }`}
        role="region"
        aria-label="Filtros do banco de questões"
      >
        {!lockedOlympiad && (
          <div className="form-field">
            <label htmlFor="filter-olympiad">Olimpíada / Prova</label>
            <select
              id="filter-olympiad"
              value={olympiad}
              onChange={(e) => updateFilter("olympiad", e.target.value)}
            >
              <option value="">Todas</option>
              {olympiadOptions.map((opt) => (
                <option key={opt} value={opt}>
                  {OLYMPIAD_LABELS[opt] || opt.toUpperCase()}
                </option>
              ))}
            </select>
          </div>
        )}

        {competencyOptions && competencyOptions.length > 0 && (
          <div className="form-field">
            <label htmlFor="filter-competency">Competência</label>
            <select
              id="filter-competency"
              value={competency}
              onChange={(e) => updateFilter("competency", e.target.value)}
            >
              <option value="">Todas</option>
              {competencyOptions.map((opt) => (
                <option key={opt.value} value={opt.value}>
                  {opt.label}
                </option>
              ))}
            </select>
          </div>
        )}

        {subtopicOptions && subtopicOptions.length > 0 && (
          <div className="form-field">
            <label htmlFor="filter-subtopic">{subtopicLabel}</label>
            <select
              id="filter-subtopic"
              value={subtopic}
              onChange={(e) => updateFilter("subtopic", e.target.value)}
            >
              <option value="">Todos</option>
              {subtopicOptions.map((opt) => (
                <option key={opt.value} value={opt.value}>
                  {opt.label}
                </option>
              ))}
            </select>
          </div>
        )}

        {!hideTopicFilter && (
          <div className="form-field">
            <label htmlFor="filter-topic">Tema</label>
            <select
              id="filter-topic"
              value={topic}
              onChange={(e) => updateFilter("topic", e.target.value)}
            >
              <option value="">Todos</option>
              {topicOptions.map((opt) => (
                <option key={opt} value={opt}>
                  {formatTopicLabel(opt)}
                </option>
              ))}
            </select>
          </div>
        )}

        {!hideLevelFilter && (
          <div className="form-field">
            <label htmlFor="filter-level">Nível</label>
            <select
              id="filter-level"
              value={level}
              onChange={(e) => updateFilter("level", e.target.value)}
            >
              <option value="">Todos</option>
              {levelOptions.map((opt) => (
                <option key={opt} value={opt}>
                  {opt}
                </option>
              ))}
            </select>
          </div>
        )}

        <div className="form-field">
          <label htmlFor="filter-difficulty">Dificuldade</label>
          <select
            id="filter-difficulty"
            value={difficulty}
            onChange={(e) => updateFilter("difficulty", e.target.value)}
          >
            <option value="">Todas</option>
            <option value="facil">Fácil</option>
            <option value="medio">Média</option>
            <option value="dificil">Difícil</option>
          </select>
        </div>

        {hasFilters && (
          <button
            type="button"
            className="btn-filter-clear"
            onClick={clearFilters}
          >
            <LuFilterX className="inline-icon" aria-hidden="true" />
            <span>Limpar</span>
          </button>
        )}
      </div>

      <div id="questoes-lista-topo" />

      {status === "loading" && (
        <div className="state-band" aria-live="polite">
          <p>Carregando questões...</p>
        </div>
      )}

      {status === "error" && (
        <div className="state-band">
          <h2 className="state-heading">Não foi possível carregar as questões agora</h2>
          <p>{errorMessage}</p>
          <p className="state-hint">
            Tente atualizar a página em alguns instantes ou continue estudando pelos conteúdos mapeados e provas oficiais.
          </p>
          <div className="state-actions">
            {errorFallbackLinks || (
              <Link to="/atividades/matematica/conteudos" className="btn-gold">
                <span>Explorar conteúdos mapeados</span>
              </Link>
            )}
          </div>
        </div>
      )}

      {status === "ready" && items.length === 0 && (
        <div className="state-band">
          <h2 className="state-heading">
            {hasFilters
              ? "Nenhuma questão encontrada para essa combinação"
              : "Nenhuma questão publicada ainda"}
          </h2>
          <p>
            {hasFilters
              ? "Tente alterar ou limpar os filtros ativos para visualizar mais questões."
              : "A estrutura do banco de questões já está pronta. Conforme novas questões autorais forem publicadas, elas aparecerão aqui para resolução interativa."}
          </p>
          {hasFilters && (
            <div className="state-actions">
              <button type="button" className="btn-gold" onClick={clearFilters}>
                Limpar filtros
              </button>
            </div>
          )}
        </div>
      )}

      {status === "ready" && items.length > 0 && (
        <div className="question-bank-results">
          <p className="results-summary tabular-num">
            {total > items.length
              ? `Mostrando ${items.length} de ${total} questões`
              : `${total} ${total === 1 ? "questão disponível" : "questões disponíveis"}`}
          </p>

          <div className="question-list">
            {items.map((q) => {
              const saved = getQuestionProgress(q._id);
              const isEssay = q.type === "dissertativa";
              const isRetrying = Boolean(retryingIds[q._id]);
              const isChoiceSubmitted = !isEssay && Boolean(saved) && !isRetrying;
              const selectedChoice = isChoiceSubmitted
                ? saved?.selectedOption || ""
                : pendingSelections[q._id] || "";
              const normalizedCorrect = normalizeOptionLabel(q.correctOption);
              const hasAnswerKey = normalizedCorrect.length > 0;
              const isHintOpen = Boolean(openHints[q._id]);
              const isSolutionOpen = Boolean(openSolutions[q._id]);
              const hasHint = Boolean(q.hint && q.hint.trim().length > 0);
              const hasSolution = Boolean(
                q.authorSolution && q.authorSolution.trim().length > 0
              );

              return (
                <article
                  key={q._id}
                  className={`question-card-editorial${
                    saved
                      ? saved.correct
                        ? " is-resolved-correct"
                        : " is-resolved-wrong"
                      : ""
                  }`}
                  data-question-id={q._id}
                >
                  <div className="question-card-top">
                    <div className="question-meta">
                      <span className="question-olympiad-tag">
                        {OLYMPIAD_LABELS[q.olympiad] || q.olympiad.toUpperCase()}
                      </span>
                      <span className="meta-tag">{q.level}</span>
                      <span className="meta-tag">{formatTopicLabel(q.topic)}</span>
                      {q.competency && (
                        <span className="meta-tag">{q.competency}</span>
                      )}
                      {q.subtopic && (
                        <span className="meta-tag">
                          {SUBTOPIC_DISPLAY_LABELS[q.subtopic] || formatTopicLabel(q.subtopic)}
                        </span>
                      )}
                      <span className={`difficulty-tag diff-${q.difficulty}`}>
                        {DIFFICULTY_LABELS[q.difficulty] || q.difficulty}
                      </span>
                      <span className="question-type-tag">
                        {isEssay ? "Dissertativa" : "Múltipla escolha"}
                      </span>
                    </div>

                    {saved && (
                      <span
                        className={`question-status-pill ${
                          saved.correct ? "is-correct" : "is-wrong"
                        }`}
                      >
                        {saved.correct ? (
                          <LuCheck className="inline-icon" aria-hidden="true" />
                        ) : (
                          <LuX className="inline-icon" aria-hidden="true" />
                        )}
                        <span>
                          {saved.selfAssessed
                            ? saved.correct
                              ? "Acerto (autoav.)"
                              : "Revisar (autoav.)"
                            : saved.correct
                              ? "Acertou"
                              : "Errou"}
                        </span>
                      </span>
                    )}
                  </div>

                  <h2 className="question-title">
                    <MathText inline text={q.title} />
                  </h2>

                  <MathText text={q.statement} className="question-statement" />

                  {q.figure?.url && (
                    <figure className="question-figure">
                      <img
                        src={q.figure.url}
                        alt={q.figure.alt}
                        loading="lazy"
                        decoding="async"
                      />
                      {q.figure.caption && (
                        <figcaption>{q.figure.caption}</figcaption>
                      )}
                    </figure>
                  )}

                  {!isEssay && q.options.length > 0 && (
                    <fieldset className="question-options-fieldset">
                      <legend className="sr-only">
                        Alternativas para {q.title}
                      </legend>
                      <div className="question-options-grid">
                        {q.options.map((opt) => {
                          const optNorm = normalizeOptionLabel(opt.label);
                          const isSelected =
                            normalizeOptionLabel(selectedChoice) === optNorm;
                          const isCorrectOption =
                            hasAnswerKey && optNorm === normalizedCorrect;

                          let stateClass = "";
                          let badgeText = "";
                          if (isChoiceSubmitted) {
                            if (isCorrectOption) {
                              stateClass = " is-correct";
                              badgeText = isSelected
                                ? "Sua escolha · Correta"
                                : "Correta";
                            } else if (isSelected) {
                              stateClass = " is-wrong";
                              badgeText = "Sua escolha";
                            }
                          } else if (isSelected) {
                            stateClass = " is-selected";
                          }

                          return (
                            <label
                              key={opt.label}
                              className={`question-option-item${stateClass}${
                                isChoiceSubmitted ? " is-locked" : ""
                              }`}
                            >
                              <input
                                type="radio"
                                name={`question-${q._id}`}
                                value={opt.label}
                                checked={isSelected}
                                disabled={isChoiceSubmitted}
                                onChange={() =>
                                  handleSelectOption(q._id, opt.label)
                                }
                                className="question-option-input"
                              />
                              <span className="question-option-letter">
                                {opt.label}
                              </span>
                              <span className="question-option-text">
                                <MathText inline text={opt.text} />
                              </span>
                              {badgeText && (
                                <span className="question-option-badge">
                                  {badgeText}
                                </span>
                              )}
                            </label>
                          );
                        })}
                      </div>
                    </fieldset>
                  )}

                  {!isEssay && isChoiceSubmitted && saved && (
                    <div
                      role="status"
                      aria-live="polite"
                      className={`question-feedback-banner ${
                        saved.correct ? "is-correct" : "is-wrong"
                      }`}
                    >
                      {saved.correct ? (
                        <LuCheck className="feedback-icon" aria-hidden="true" />
                      ) : (
                        <LuX className="feedback-icon" aria-hidden="true" />
                      )}
                      <div>
                        <strong>
                          {saved.correct
                            ? "Resposta correta!"
                            : "Alternativa incorreta."}
                        </strong>{" "}
                        {saved.correct ? (
                          <span>
                            Você marcou a alternativa{" "}
                            <strong>{saved.selectedOption}</strong>.
                          </span>
                        ) : (
                          <span>
                            Você marcou{" "}
                            <strong>{saved.selectedOption}</strong>
                            {hasAnswerKey ? (
                              <>
                                , mas a alternativa correta é{" "}
                                <strong>{q.correctOption}</strong>.
                              </>
                            ) : (
                              "."
                            )}
                          </span>
                        )}
                      </div>
                    </div>
                  )}

                  {!isEssay && !hasAnswerKey && (
                    <p className="question-no-key-note">
                      Gabarito objetivo ainda não cadastrado para esta questão.
                      Consulte a solução comentada quando disponível.
                    </p>
                  )}

                  {isEssay && (
                    <div className="question-draft-field">
                      <label htmlFor={`draft-${q._id}`}>
                        Seu rascunho / resolução
                      </label>
                      <textarea
                        id={`draft-${q._id}`}
                        rows={4}
                        value={drafts[q._id] || ""}
                        onChange={(e) => handleDraftChange(q._id, e.target.value)}
                        placeholder="Registre seus passos, ideias ou resposta final antes de abrir a solução comentada..."
                      />
                      <span className="question-draft-hint">
                        Rascunho salvo apenas neste navegador (não é enviado ao
                        servidor).
                      </span>
                    </div>
                  )}

                  <div className="question-actions-row">
                    {!isEssay && hasAnswerKey && !isChoiceSubmitted && (
                      <button
                        type="button"
                        className="btn-exam-primary"
                        disabled={!selectedChoice}
                        onClick={() => handleConfirmChoice(q)}
                      >
                        <LuCheck className="inline-icon" aria-hidden="true" />
                        <span>Confirmar resposta</span>
                      </button>
                    )}

                    {!isEssay && isChoiceSubmitted && (
                      <button
                        type="button"
                        className="btn-exam-secondary"
                        onClick={() => handleRetry(q._id)}
                      >
                        <LuRotateCcw className="inline-icon" aria-hidden="true" />
                        <span>Tentar novamente</span>
                      </button>
                    )}

                    {hasHint && (
                      <button
                        type="button"
                        className="btn-question-toggle"
                        aria-expanded={isHintOpen}
                        onClick={() => toggleHint(q._id)}
                      >
                        <LuLightbulb className="inline-icon" aria-hidden="true" />
                        <span>{isHintOpen ? "Ocultar dica" : "Ver dica"}</span>
                        {isHintOpen ? (
                          <LuChevronUp className="inline-icon" aria-hidden="true" />
                        ) : (
                          <LuChevronDown className="inline-icon" aria-hidden="true" />
                        )}
                      </button>
                    )}

                    {hasSolution && (
                      <button
                        type="button"
                        className="btn-question-toggle"
                        aria-expanded={isSolutionOpen}
                        onClick={() => toggleSolution(q._id)}
                      >
                        <LuBookOpenCheck
                          className="inline-icon"
                          aria-hidden="true"
                        />
                        <span>
                          {isSolutionOpen
                            ? "Ocultar solução comentada"
                            : "Ver solução comentada"}
                        </span>
                        {isSolutionOpen ? (
                          <LuChevronUp className="inline-icon" aria-hidden="true" />
                        ) : (
                          <LuChevronDown className="inline-icon" aria-hidden="true" />
                        )}
                      </button>
                    )}
                  </div>

                  {hasHint && isHintOpen && (
                    <div className="question-callout hint-callout">
                      <div className="question-callout-title">
                        <LuLightbulb className="inline-icon" aria-hidden="true" />
                        <span>Dica</span>
                      </div>
                      <MathText text={q.hint || ""} />
                    </div>
                  )}

                  {hasSolution && isSolutionOpen && (
                    <div className="question-callout solution-callout">
                      <div className="question-callout-title">
                        <LuBookOpenCheck
                          className="inline-icon"
                          aria-hidden="true"
                        />
                        <span>Solução comentada passo a passo</span>
                      </div>
                      <MathText text={q.authorSolution || ""} />
                    </div>
                  )}

                  {isEssay && (isSolutionOpen || !hasSolution || Boolean(saved)) && (
                    <div
                      className="question-self-assess"
                      role="group"
                      aria-label={`Autoavaliação para ${q.title}`}
                    >
                      <span className="self-assess-label">
                        Como foi sua resolução?
                      </span>
                      <div className="self-assess-actions">
                        <button
                          type="button"
                          aria-pressed={Boolean(saved?.correct)}
                          className={`btn-self-assess is-correct${
                            saved?.correct ? " active" : ""
                          }`}
                          onClick={() => handleSelfAssess(q._id, true)}
                        >
                          <LuCheck className="inline-icon" aria-hidden="true" />
                          <span>Acertei / cheguei ao resultado</span>
                        </button>
                        <button
                          type="button"
                          aria-pressed={Boolean(saved && !saved.correct)}
                          className={`btn-self-assess is-wrong${
                            saved && !saved.correct ? " active" : ""
                          }`}
                          onClick={() => handleSelfAssess(q._id, false)}
                        >
                          <LuX className="inline-icon" aria-hidden="true" />
                          <span>Preciso revisar</span>
                        </button>
                      </div>
                    </div>
                  )}

                  <div className="question-card-footer">
                    <p className="question-source">{q.sourceNote}</p>
                    <Link
                      to={`/contato?${new URLSearchParams({
                        subject: "erro-questao",
                        context: `Questão: ${q.title} (ID: ${q._id} · ${OLYMPIAD_LABELS[q.olympiad] || q.olympiad.toUpperCase()} · ${q.level})`,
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

          <LoadMoreFooter
            shownCount={items.length}
            totalCount={total}
            itemLabelSingular="questão"
            itemLabelPlural="questões"
            step={PAGE_LIMIT}
            loading={loadingMore}
            onLoadMore={() => {
              void handleLoadMore();
            }}
          />
        </div>
      )}

      {bottomBand}

      <div className="back-wrap">
        <Link to="/atividades/matematica" className="btn-back">
          <LuArrowLeft className="inline-icon" aria-hidden="true" />
          <span>Voltar para Matemática</span>
        </Link>
      </div>
    </section>
  );
}
