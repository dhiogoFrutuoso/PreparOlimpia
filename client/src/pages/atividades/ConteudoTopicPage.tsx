import { useEffect, useMemo, useState } from "react";
import {
  LuArrowLeft,
  LuArrowRight,
  LuBookmark,
  LuBookmarkCheck,
  LuCheck,
  LuClock,
  LuExternalLink,
  LuFileCheck2,
  LuFileText,
  LuFilterX,
  LuLightbulb,
  LuPlay,
  LuShuffle,
  LuX,
} from "react-icons/lu";
import { Link, useParams, useSearchParams } from "react-router-dom";
import { ListSearchBar } from "../../components/common/ListSearchBar";
import { LoadMoreFooter } from "../../components/common/LoadMoreFooter";
import { Breadcrumb } from "../../components/layout/Breadcrumb";
import { VideoPlayerEmbed } from "../../components/videos/VideoPlayerEmbed";
import { MATEMATICA_TOPICOS } from "../../config/navigation";
import { useAuth } from "../../context/AuthContext";
import { MATH_TOPIC_GUIDES } from "../../data/topicGuides";
import { api } from "../../lib/api";
import { useUrlSearchQuery } from "../../lib/useUrlSearchQuery";
import { getYouTubeEmbedInfo } from "../../lib/youtube";
import type {
  ExamFacetOption,
  ExamQuestionFacets,
  ExamQuestionTagItem,
  QuestionDifficulty,
  VideoLessonItem,
  VideoPlatform,
} from "../../types";

type FilterKey =
  | "olympiad"
  | "year"
  | "level"
  | "phase"
  | "topic"
  | "difficulty";

const PAGE_STEP = 10;

const OLYMPIAD_LABELS: Record<string, string> = {
  mandacaru: "Mandacaru",
  canguru: "Canguru",
  obmep: "OBMEP",
  obm: "OBM",
  cactus: "Cactus",
  omif: "OMIF",
  oba: "OBA",
  obafog: "OBAFOG",
};

const DIFFICULTY_LABELS: Record<QuestionDifficulty, string> = {
  facil: "Fácil",
  medio: "Média",
  dificil: "Difícil",
};

const VIDEO_PLATFORM_LABELS: Record<VideoPlatform, string> = {
  "portal-obmep": "Portal da OBMEP",
  youtube: "YouTube",
  "khan-academy": "Khan Academy",
  outro: "Portal oficial",
};

function formatVideoMinutes(minutes: number): string {
  if (minutes < 60) return `${minutes} min`;
  const h = Math.floor(minutes / 60);
  const m = minutes % 60;
  return m === 0 ? `${h}h` : `${h}h ${m}min`;
}

const TOPIC_LABELS: Record<string, string> = Object.fromEntries(
  MATEMATICA_TOPICOS.map((t) => [t.slug, t.label])
);

const FILTER_LABELS: Record<FilterKey, string> = {
  olympiad: "Olimpíada",
  year: "Ano",
  level: "Nível",
  phase: "Fase",
  topic: "Tema",
  difficulty: "Dificuldade",
};

function parseParamList(raw: string | null): string[] {
  if (!raw) return [];
  const result: string[] = [];
  for (const part of raw.split(",")) {
    const trimmed = part.trim();
    if (trimmed && !result.includes(trimmed)) {
      result.push(trimmed);
    }
  }
  return result;
}

function formatOptionLabel(key: FilterKey, value: string): string {
  if (key === "olympiad") return OLYMPIAD_LABELS[value] || value.toUpperCase();
  if (key === "difficulty") {
    return DIFFICULTY_LABELS[value as QuestionDifficulty] || value;
  }
  if (key === "topic") return TOPIC_LABELS[value] || value;
  return value;
}

function formatQuestionCode(item: ExamQuestionTagItem): string {
  const olympiadName = OLYMPIAD_LABELS[item.olympiad] || item.olympiad.toUpperCase();
  const qNum = String(item.questionNumber).padStart(2, "0");
  return `${olympiadName} ${item.year} • ${item.level} • Q${qNum}`;
}

function mergeSelectedWithOptions<T extends string | number>(
  options: ExamFacetOption<T>[],
  selected: string[],
  sortFn: (a: { value: string; count: number }, b: { value: string; count: number }) => number
): Array<{ value: string; count: number }> {
  const map = new Map<string, number>();
  for (const opt of options) {
    map.set(String(opt.value), opt.count);
  }
  for (const sel of selected) {
    if (!map.has(sel)) {
      map.set(sel, 0);
    }
  }
  return Array.from(map.entries())
    .map(([value, count]) => ({ value, count }))
    .sort(sortFn);
}

const EMPTY_FACETS: ExamQuestionFacets = {
  olympiads: [],
  years: [],
  levels: [],
  phases: [],
  topics: [],
  difficulties: [],
};

export function ConteudoTopicPage() {
  const { slug } = useParams<{ slug: string }>();
  const [searchParams, setSearchParams] = useSearchParams();
  const { toggleVideoWatched, toggleVideoSaved, getVideoProgress } = useAuth();
  const topicMeta = MATEMATICA_TOPICOS.find((item) => item.slug === slug);
  const topicGuide = topicMeta ? MATH_TOPIC_GUIDES[topicMeta.slug] : undefined;

  const [recommendedVideos, setRecommendedVideos] = useState<VideoLessonItem[]>([]);
  const [videosStatus, setVideosStatus] = useState<"loading" | "ready" | "error">(
    "loading"
  );
  const [openVideoPlayers, setOpenVideoPlayers] = useState<Record<string, boolean>>({});

  const selectedOlympiads = useMemo(
    () => parseParamList(searchParams.get("olympiad")).map((v) => v.toLowerCase()),
    [searchParams]
  );
  const selectedYears = useMemo(
    () => parseParamList(searchParams.get("year")),
    [searchParams]
  );
  const selectedLevels = useMemo(
    () => parseParamList(searchParams.get("level")),
    [searchParams]
  );
  const selectedPhases = useMemo(
    () => parseParamList(searchParams.get("phase")),
    [searchParams]
  );
  const selectedDifficulties = useMemo(
    () => parseParamList(searchParams.get("difficulty")),
    [searchParams]
  );
  const selectedTopics = useMemo(() => {
    const rawTopic = searchParams.get("topic");
    if (rawTopic !== null) {
      return parseParamList(rawTopic);
    }
    return topicMeta ? [topicMeta.slug] : [];
  }, [searchParams, topicMeta]);

  const selectedByKey: Record<FilterKey, string[]> = useMemo(
    () => ({
      olympiad: selectedOlympiads,
      year: selectedYears,
      level: selectedLevels,
      phase: selectedPhases,
      topic: selectedTopics,
      difficulty: selectedDifficulties,
    }),
    [
      selectedOlympiads,
      selectedYears,
      selectedLevels,
      selectedPhases,
      selectedTopics,
      selectedDifficulties,
    ]
  );

  const olympiadParam = selectedOlympiads.join(",");
  const yearParam = selectedYears.join(",");
  const levelParam = selectedLevels.join(",");
  const phaseParam = selectedPhases.join(",");
  const topicParam = selectedTopics.join(",");
  const difficultyParam = selectedDifficulties.join(",");
  const {
    query: searchQuery,
    inputValue: searchInput,
    onInputChange: handleSearchChange,
    resetSearch,
  } = useUrlSearchQuery(searchParams, setSearchParams);

  const [items, setItems] = useState<ExamQuestionTagItem[]>([]);
  const [totalCount, setTotalCount] = useState<number>(0);
  const [facets, setFacets] = useState<ExamQuestionFacets>(EMPTY_FACETS);
  const [status, setStatus] = useState<"loading" | "ready" | "error">("loading");
  const [loadingMore, setLoadingMore] = useState(false);
  const [errorMessage, setErrorMessage] = useState("");

  useEffect(() => {
    if (!topicMeta) return;

    let cancelled = false;
    setStatus("loading");
    setLoadingMore(false);
    setErrorMessage("");

    const params: Record<string, string> = {
      area: "matematica",
      limit: String(PAGE_STEP),
      skip: "0",
    };
    if (topicParam) params.topic = topicParam;
    if (olympiadParam) params.olympiad = olympiadParam;
    if (yearParam) params.year = yearParam;
    if (levelParam) params.level = levelParam;
    if (phaseParam) params.phase = phaseParam;
    if (difficultyParam) params.difficulty = difficultyParam;
    if (searchQuery) params.q = searchQuery;

    api
      .getExamQuestions(params)
      .then((res) => {
        if (cancelled) return;
        setItems(res.items);
        setTotalCount(res.total);
        if (res.facets) {
          setFacets(res.facets);
        } else {
          setFacets({
            olympiads: res.filters.olympiads.map((value) => ({ value, count: 0 })),
            years: res.filters.years.map((value) => ({ value, count: 0 })),
            levels: res.filters.levels.map((value) => ({ value, count: 0 })),
            phases: (res.filters.phases || []).map((value) => ({ value, count: 0 })),
            topics: (res.filters.topics || []).map((value) => ({ value, count: 0 })),
            difficulties: (res.filters.difficulties || []).map((value) => ({
              value,
              count: 0,
            })),
          });
        }
        setStatus("ready");
      })
      .catch((err) => {
        if (cancelled) return;
        setErrorMessage(
          err instanceof Error
            ? err.message
            : "Não foi possível carregar as questões mapeadas."
        );
        setStatus("error");
      });

    return () => {
      cancelled = true;
    };
  }, [
    topicMeta,
    topicParam,
    olympiadParam,
    yearParam,
    levelParam,
    phaseParam,
    difficultyParam,
    searchQuery,
  ]);

  async function handleLoadMore() {
    if (!topicMeta || loadingMore || items.length >= totalCount) return;
    setLoadingMore(true);
    try {
      const params: Record<string, string> = {
        area: "matematica",
        limit: String(PAGE_STEP),
        skip: String(items.length),
      };
      if (topicParam) params.topic = topicParam;
      if (olympiadParam) params.olympiad = olympiadParam;
      if (yearParam) params.year = yearParam;
      if (levelParam) params.level = levelParam;
      if (phaseParam) params.phase = phaseParam;
      if (difficultyParam) params.difficulty = difficultyParam;
      if (searchQuery) params.q = searchQuery;

      const res = await api.getExamQuestions(params);
      setItems((prev) => {
        const seen = new Set(prev.map((x) => x._id));
        const appended = res.items.filter((x) => !seen.has(x._id));
        return [...prev, ...appended];
      });
      setTotalCount(res.total);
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

  useEffect(() => {
    if (!topicMeta) return;
    let cancelled = false;
    setVideosStatus("loading");
    api
      .getVideos({ topic: topicMeta.slug, limit: "4" })
      .then((res) => {
        if (cancelled) return;
        setRecommendedVideos(res.items);
        setVideosStatus("ready");
      })
      .catch(() => {
        if (cancelled) return;
        setRecommendedVideos([]);
        setVideosStatus("error");
      });
    return () => {
      cancelled = true;
    };
  }, [topicMeta]);

  function addFilterValue(key: FilterKey, value: string) {
    if (!value) return;
    const current = selectedByKey[key];
    if (current.includes(value)) return;
    const nextValues = [...current, value];

    const next = new URLSearchParams(searchParams);
    if (key === "topic") {
      if (
        nextValues.length === 1 &&
        topicMeta &&
        nextValues[0] === topicMeta.slug
      ) {
        next.delete("topic");
      } else {
        next.set("topic", nextValues.join(","));
      }
    } else {
      next.set(key, nextValues.join(","));
    }

    setSearchParams(next, { replace: true });
  }

  function removeFilterValue(key: FilterKey, value: string) {
    const current = selectedByKey[key];
    const nextValues = current.filter((item) => item !== value);

    const next = new URLSearchParams(searchParams);
    if (key === "topic") {
      if (
        nextValues.length === 1 &&
        topicMeta &&
        nextValues[0] === topicMeta.slug
      ) {
        next.delete("topic");
      } else {
        next.set("topic", nextValues.join(","));
      }
    } else if (nextValues.length > 0) {
      next.set(key, nextValues.join(","));
    } else {
      next.delete(key);
    }

    setSearchParams(next, { replace: true });
  }

  function clearFilters() {
    resetSearch();
    setSearchParams({}, { replace: true });
  }

  const extraTopicFilter =
    searchParams.get("topic") !== null &&
    !(selectedTopics.length === 1 && topicMeta && selectedTopics[0] === topicMeta.slug);

  const hasFilters = Boolean(
    selectedOlympiads.length ||
      selectedYears.length ||
      selectedLevels.length ||
      selectedPhases.length ||
      selectedDifficulties.length ||
      extraTopicFilter ||
      searchQuery
  );

  const facetGroups = useMemo(() => {
    const topicOrder = new Map(MATEMATICA_TOPICOS.map((t, i) => [t.slug, i]));
    const diffOrder = new Map([
      ["facil", 0],
      ["medio", 1],
      ["dificil", 2],
    ]);

    return [
      {
        key: "olympiad" as FilterKey,
        title: "Olimpíada",
        placeholder: "Selecionar olimpíada",
        options: mergeSelectedWithOptions(
          facets.olympiads,
          selectedOlympiads,
          (a, b) => a.value.localeCompare(b.value, "pt-BR")
        ),
      },
      {
        key: "year" as FilterKey,
        title: "Ano",
        placeholder: "Selecionar ano",
        options: mergeSelectedWithOptions(
          facets.years,
          selectedYears,
          (a, b) => Number(b.value) - Number(a.value)
        ),
      },
      {
        key: "level" as FilterKey,
        title: "Nível",
        placeholder: "Selecionar nível",
        options: mergeSelectedWithOptions(
          facets.levels,
          selectedLevels,
          (a, b) => a.value.localeCompare(b.value, "pt-BR", { numeric: true })
        ),
      },
      {
        key: "phase" as FilterKey,
        title: "Fase",
        placeholder: "Selecionar fase",
        options: mergeSelectedWithOptions(
          facets.phases,
          selectedPhases,
          (a, b) => a.value.localeCompare(b.value, "pt-BR", { numeric: true })
        ),
      },
      {
        key: "topic" as FilterKey,
        title: "Tema",
        placeholder: "Selecionar tema",
        options: mergeSelectedWithOptions(
          facets.topics,
          selectedTopics,
          (a, b) => (topicOrder.get(a.value) ?? 99) - (topicOrder.get(b.value) ?? 99)
        ),
      },
      {
        key: "difficulty" as FilterKey,
        title: "Dificuldade",
        placeholder: "Selecionar dificuldade",
        options: mergeSelectedWithOptions(
          facets.difficulties,
          selectedDifficulties,
          (a, b) => (diffOrder.get(a.value) ?? 99) - (diffOrder.get(b.value) ?? 99)
        ),
      },
    ];
  }, [
    facets,
    selectedOlympiads,
    selectedYears,
    selectedLevels,
    selectedPhases,
    selectedTopics,
    selectedDifficulties,
  ]);

  const activeCategoryRows = useMemo(
    () =>
      facetGroups
        .filter((group) => selectedByKey[group.key].length > 0)
        .map((group) => ({
          key: group.key,
          title: group.title,
          values: selectedByKey[group.key].map((value) => {
            const match = group.options.find((opt) => opt.value === value);
            return {
              value,
              label: formatOptionLabel(group.key, value),
              count: match?.count,
            };
          }),
        })),
    [facetGroups, selectedByKey]
  );

  if (!topicMeta) {
    return (
      <section className="view active" aria-labelledby="topico-not-found">
        <Breadcrumb
          items={[
            { label: "Início", to: "/" },
            { label: "Atividades", to: "/atividades" },
            { label: "Matemática", to: "/atividades/matematica" },
            { label: "Conteúdos específicos", to: "/atividades/matematica/conteudos" },
            { label: "Não encontrado" },
          ]}
        />
        <header className="page-intro">
          <h1 id="topico-not-found">Conteúdo não encontrado</h1>
          <p>Selecione um dos temas disponíveis em Conteúdos específicos.</p>
        </header>
        <div className="back-wrap">
          <Link to="/atividades/matematica/conteudos" className="btn-back">
            <LuArrowLeft className="inline-icon" aria-hidden="true" />
            <span>Voltar para Conteúdos</span>
          </Link>
        </div>
      </section>
    );
  }

  return (
    <section className="view active editorial-section" aria-labelledby="topic-title">
      <Breadcrumb
        items={[
          { label: "Início", to: "/" },
          { label: "Atividades", to: "/atividades" },
          { label: "Matemática", to: "/atividades/matematica" },
          { label: "Questões oficiais", to: "/atividades/matematica/oficiais" },
          { label: "Conteúdos específicos", to: "/atividades/matematica/conteudos" },
          { label: topicMeta.label },
        ]}
      />

      <header className="page-intro">
        <span className="origin-badge origin-official">
          Acervo oficial · questões mapeadas de provas oficiais
        </span>
        <h1 id="topic-title">{topicMeta.label}</h1>
        <p>{topicMeta.description}</p>
      </header>

      <nav className="topic-switcher" aria-label="Alternar conteúdo de Matemática">
        {MATEMATICA_TOPICOS.map((topic) => (
          <Link
            key={topic.slug}
            to={`/atividades/matematica/conteudos/${topic.slug}`}
            className={`topic-switcher-link${topic.slug === topicMeta.slug ? " active" : ""}`}
            aria-current={topic.slug === topicMeta.slug ? "page" : undefined}
          >
            {topic.label}
          </Link>
        ))}
      </nav>

      {topicGuide && (
        <section
          className="topic-guide-band"
          aria-labelledby="topic-guide-heading"
        >
          <div className="topic-guide-main">
            <h2 id="topic-guide-heading" className="topic-guide-heading">
              Resumo rápido do tema
            </h2>
            <p className="topic-guide-summary">{topicGuide.summary}</p>
            <div className="topic-guide-grid">
              <div>
                <h3 className="topic-guide-subheading">Conceitos-chave</h3>
                <ul className="topic-guide-list">
                  {topicGuide.keyConcepts.map((concept) => (
                    <li key={concept}>{concept}</li>
                  ))}
                </ul>
              </div>
              <div>
                <h3 className="topic-guide-subheading">Dicas de prova</h3>
                <ul className="topic-guide-list">
                  {topicGuide.examTips.map((tip) => (
                    <li key={tip}>{tip}</li>
                  ))}
                </ul>
              </div>
            </div>
          </div>

          <div className="topic-quick-links" aria-label="Atalhos de estudo do tema">
            <Link
              to={`/atividades/matematica/mistos?topic=${topicMeta.slug}`}
              className="btn-topic-primary"
            >
              <LuShuffle className="inline-icon" aria-hidden="true" />
              <span>Questões autorais de {topicMeta.label}</span>
            </Link>
            <Link
              to={`/atividades/simulados?topic=${topicMeta.slug}`}
              className="btn-topic-secondary"
            >
              <LuClock className="inline-icon" aria-hidden="true" />
              <span>Montar simulado</span>
            </Link>
            <Link
              to={`/atividades/videoaulas?topic=${topicMeta.slug}`}
              className="btn-topic-secondary"
            >
              <LuPlay className="inline-icon" aria-hidden="true" />
              <span>Ver videoaulas do tema</span>
            </Link>
          </div>
        </section>
      )}

      <div
        className="faceted-filters"
        role="region"
        aria-label="Filtros multifacetados de questões"
      >
        <ListSearchBar
          id="topic-questions-search"
          label="Pesquisar questões"
          placeholder="Pesquisar por tema, olimpíada, ano, nível ou nº da questão (ex: OMIF 2026 Q03, Cactus)..."
          value={searchInput}
          onChange={handleSearchChange}
          ariaLabel="Pesquisar questões mapeadas"
        />

        <div className="editorial-filter-bar cols-6">
          {facetGroups.map((group) => {
            const selected = selectedByKey[group.key];
            const availableOptions = group.options.filter(
              (opt) => !selected.includes(opt.value)
            );
            const selectId = `topic-filter-${group.key}`;

            return (
              <div key={group.key} className="form-field">
                <label htmlFor={selectId}>{group.title}</label>
                <select
                  id={selectId}
                  value=""
                  disabled={availableOptions.length === 0}
                  onChange={(e) => addFilterValue(group.key, e.target.value)}
                >
                  <option value="">
                    {availableOptions.length === 0
                      ? "Todas selecionadas"
                      : group.placeholder}
                  </option>
                  {availableOptions.map((opt) => {
                    const label = formatOptionLabel(group.key, opt.value);
                    return (
                      <option key={opt.value} value={opt.value}>
                        {opt.count > 0 ? `${label} (${opt.count})` : label}
                      </option>
                    );
                  })}
                </select>
              </div>
            );
          })}
        </div>

        {(activeCategoryRows.length > 0 || hasFilters) && (
          <div className="faceted-selected-area">
            <div className="faceted-selected-header">
              <span className="faceted-selected-label">Filtros selecionados</span>
              {hasFilters && (
                <button
                  type="button"
                  className="btn-filter-clear"
                  onClick={clearFilters}
                >
                  <LuFilterX className="inline-icon" aria-hidden="true" />
                  <span>Limpar filtros</span>
                </button>
              )}
            </div>

            {activeCategoryRows.length > 0 && (
              <div className="faceted-groups" aria-label="Filtros ativos por categoria">
                {activeCategoryRows.map((row) => (
                  <div
                    key={row.key}
                    className="facet-group"
                    role="group"
                    aria-label={row.title}
                  >
                    <span className="facet-legend">{row.title}</span>
                    <div className="facet-options">
                      {row.values.map((item) => (
                        <button
                          key={`${row.key}:${item.value}`}
                          type="button"
                          className="facet-chip selected-card"
                          onClick={() => removeFilterValue(row.key, item.value)}
                          aria-label={`Remover filtro ${FILTER_LABELS[row.key]}: ${item.label}`}
                        >
                          <span className="facet-chip-label">{item.label}</span>
                          <LuX className="facet-chip-remove" aria-hidden="true" />
                        </button>
                      ))}
                    </div>
                  </div>
                ))}
              </div>
            )}
          </div>
        )}
      </div>

      {status === "loading" && (
        <div className="state-band" aria-live="polite">
          <p>Carregando questões mapeadas...</p>
        </div>
      )}

      {status === "error" && (
        <div className="state-band">
          <h2 className="state-heading">Banco de dados ainda não conectado</h2>
          <p>{errorMessage}</p>
          <p className="state-hint">
            Configure <code>MONGODB_URI</code> em <code>server/.env</code> e
            execute <code>npm run seed</code> para carregar o índice de questões
            mapeadas.
          </p>
          <div className="state-actions">
            <Link to="/olimpiadas/obmep/provas" className="btn-gold">
              <span>Ver página de provas da OBMEP</span>
              <LuExternalLink className="inline-icon" aria-hidden="true" />
            </Link>
          </div>
        </div>
      )}

      {status === "ready" && items.length === 0 && (
        <div className="state-band">
          <h2 className="state-heading">
            {hasFilters
              ? "Nenhuma questão encontrada com esses filtros"
              : "Ainda não há questões mapeadas neste tema"}
          </h2>
          <p>
            {hasFilters
              ? "Remova ou ajuste algum dos filtros ativos para ampliar os resultados."
              : "O mapeamento está em expansão contínua para novas edições e olimpíadas."}
          </p>
          <div className="state-actions">
            {hasFilters ? (
              <button type="button" className="btn-gold" onClick={clearFilters}>
                Limpar filtros
              </button>
            ) : (
              <Link to="/olimpiadas/obmep/provas" className="btn-gold">
                <span>Abrir provas antigas da OBMEP</span>
                <LuExternalLink className="inline-icon" aria-hidden="true" />
              </Link>
            )}
          </div>
        </div>
      )}

      {status === "ready" && items.length > 0 && (
        <div className="mapped-questions-section">
          <p className="results-summary tabular-num">
            {totalCount > items.length
              ? `Mostrando ${items.length} de ${totalCount} questões mapeadas`
              : `${totalCount} ${totalCount === 1 ? "questão mapeada" : "questões mapeadas"}`}
          </p>

          <ul className="mapped-question-list">
            {items.map((item) => (
              <li key={item._id} className="mapped-question-row">
                <div className="mapped-question-top">
                  <span className="mapped-question-code tabular-num">
                    {formatQuestionCode(item)}
                    {item.phase ? ` · ${item.phase}` : ""}
                  </span>
                  <span className={`difficulty-tag diff-${item.difficulty}`}>
                    {DIFFICULTY_LABELS[item.difficulty]}
                  </span>
                </div>

                <h3>{item.title}</h3>
                {item.summary && (
                  <p className="mapped-question-summary">{item.summary}</p>
                )}

                {item.subtopics.length > 0 && (
                  <ul className="subtopic-list" aria-label="Subtópicos">
                    {item.subtopics.map((sub) => (
                      <li key={sub}>{sub.replace(/-/g, " ")}</li>
                    ))}
                  </ul>
                )}

                <div className="exam-row-actions">
                  <a
                    href={item.examPdfUrl}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="btn-exam-primary"
                  >
                    <LuFileText className="inline-icon" aria-hidden="true" />
                    <span>Prova oficial (PDF)</span>
                  </a>

                  {item.answerKeyUrl && (
                    <a
                      href={item.answerKeyUrl}
                      target="_blank"
                      rel="noopener noreferrer"
                      className="btn-exam-secondary"
                    >
                      <LuFileCheck2 className="inline-icon" aria-hidden="true" />
                      <span>Gabarito (PDF)</span>
                    </a>
                  )}

                  {item.solutionUrl && (
                    <a
                      href={item.solutionUrl}
                      target="_blank"
                      rel="noopener noreferrer"
                      className="btn-exam-secondary"
                    >
                      <LuLightbulb className="inline-icon" aria-hidden="true" />
                      <span>
                        {/youtu\.?be/i.test(item.solutionUrl)
                          ? "Resolução (Vídeo)"
                          : "Resolução (PDF)"}
                      </span>
                    </a>
                  )}

                  <Link
                    to={`/olimpiadas/${item.olympiad}/provas?year=${item.year}`}
                    className="btn-exam-link"
                  >
                    <span>Ver edição {item.year}</span>
                  </Link>
                </div>
              </li>
            ))}
          </ul>

          <LoadMoreFooter
            shownCount={items.length}
            totalCount={totalCount}
            itemLabelSingular="questão mapeada"
            itemLabelPlural="questões mapeadas"
            step={PAGE_STEP}
            loading={loadingMore}
            onLoadMore={() => {
              void handleLoadMore();
            }}
          />
        </div>
      )}

      <section
        className="topic-recommended-videos"
        aria-labelledby="topic-videos-heading"
      >
        <div className="topic-videos-header">
          <div>
            <h2 id="topic-videos-heading" className="section-heading">
              Videoaulas e cursos recomendados
            </h2>
            <p className="topic-videos-lead">
              Aulas gratuitas externas sobre {topicMeta.label}, com crédito aos
              autores.
            </p>
          </div>
          <Link
            to={`/atividades/videoaulas?topic=${topicMeta.slug}`}
            className="btn-exam-link"
          >
            <span>Ver todas</span>
            <LuArrowRight className="inline-icon" aria-hidden="true" />
          </Link>
        </div>

        {videosStatus === "loading" && (
          <p className="topic-videos-note">Carregando recomendações...</p>
        )}

        {videosStatus === "ready" && recommendedVideos.length > 0 && (
          <ul className="topic-video-list">
            {recommendedVideos.map((video) => {
              const prog = getVideoProgress(video._id);
              const isWatched = Boolean(prog?.watched);
              const isSaved = Boolean(prog?.saved);
              const embedInfo = getYouTubeEmbedInfo(video.url);
              const isPlayerOpen = Boolean(openVideoPlayers[video._id]);
              return (
                <li key={video._id} className="topic-video-item">
                  <div className="video-lesson-meta">
                    <span className="video-format-tag">
                      {video.format === "curso" ? "Curso" : "Aula"}
                    </span>
                    <span className="meta-tag">
                      {VIDEO_PLATFORM_LABELS[video.platform] || video.platform}
                    </span>
                    <span className="video-duration-tag tabular-num">
                      <LuClock className="inline-icon" aria-hidden="true" />
                      <span>{formatVideoMinutes(video.durationMinutes)}</span>
                    </span>
                  </div>
                  <h3>{video.title}</h3>
                  <p className="video-author-credit">
                    Crédito:{" "}
                    {video.authorUrl ? (
                      <a
                        href={video.authorUrl}
                        target="_blank"
                        rel="noopener noreferrer"
                        className="legal-inline-link"
                      >
                        {video.author}
                      </a>
                    ) : (
                      <strong>{video.author}</strong>
                    )}
                  </p>
                  <div className="video-lesson-actions">
                    {embedInfo && (
                      <button
                        type="button"
                        className="btn-exam-primary"
                        aria-expanded={isPlayerOpen}
                        onClick={() =>
                          setOpenVideoPlayers((prev) => ({
                            ...prev,
                            [video._id]: !prev[video._id],
                          }))
                        }
                      >
                        {isPlayerOpen ? (
                          <LuX className="inline-icon" aria-hidden="true" />
                        ) : (
                          <LuPlay className="inline-icon" aria-hidden="true" />
                        )}
                        <span>{isPlayerOpen ? "Ocultar player" : "Assistir no site"}</span>
                      </button>
                    )}
                    <a
                      href={video.url}
                      target="_blank"
                      rel="noopener noreferrer"
                      className={embedInfo ? "btn-exam-secondary" : "btn-exam-primary"}
                    >
                      {!embedInfo && <LuPlay className="inline-icon" aria-hidden="true" />}
                      <span>{embedInfo ? "Abrir no YouTube" : "Abrir aula oficial"}</span>
                      <LuExternalLink className="inline-icon" aria-hidden="true" />
                    </a>
                    <button
                      type="button"
                      className={`btn-video-toggle${isWatched ? " is-active-watched" : ""}`}
                      aria-pressed={isWatched}
                      onClick={() => toggleVideoWatched(video._id)}
                    >
                      <LuCheck className="inline-icon" aria-hidden="true" />
                      <span>{isWatched ? "Assistida" : "Marcar assistida"}</span>
                    </button>
                    <button
                      type="button"
                      className={`btn-video-toggle${isSaved ? " is-active-saved" : ""}`}
                      aria-pressed={isSaved}
                      onClick={() => toggleVideoSaved(video._id)}
                    >
                      {isSaved ? (
                        <LuBookmarkCheck className="inline-icon" aria-hidden="true" />
                      ) : (
                        <LuBookmark className="inline-icon" aria-hidden="true" />
                      )}
                      <span>{isSaved ? "Salva" : "Salvar"}</span>
                    </button>
                  </div>
                  {embedInfo && isPlayerOpen && (
                    <VideoPlayerEmbed
                      title={video.title}
                      author={video.author}
                      authorUrl={video.authorUrl}
                      sourceUrl={video.url}
                      embed={embedInfo}
                      onClose={() =>
                        setOpenVideoPlayers((prev) => ({
                          ...prev,
                          [video._id]: false,
                        }))
                      }
                    />
                  )}
                </li>
              );
            })}
          </ul>
        )}

        {(videosStatus === "error" ||
          (videosStatus === "ready" && recommendedVideos.length === 0)) && (
          <p className="topic-videos-note">
            Consulte a página de{" "}
            <Link
              to={`/atividades/videoaulas?topic=${topicMeta.slug}`}
              className="legal-inline-link"
            >
              videoaulas e cursos gratuitos
            </Link>{" "}
            para ver a curadoria completa deste tema.
          </p>
        )}
      </section>

      <div className="back-wrap">
        <Link to="/atividades/matematica/conteudos" className="btn-back">
          <LuArrowLeft className="inline-icon" aria-hidden="true" />
          <span>Voltar para Conteúdos específicos</span>
        </Link>
      </div>
    </section>
  );
}
