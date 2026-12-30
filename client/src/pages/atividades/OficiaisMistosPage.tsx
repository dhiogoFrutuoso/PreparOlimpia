import { useEffect, useMemo, useState } from "react";
import {
  LuArrowLeft,
  LuExternalLink,
  LuFileCheck2,
  LuFileText,
  LuFilterX,
  LuLightbulb,
  LuX,
} from "react-icons/lu";
import { Link, useSearchParams } from "react-router-dom";
import { ListSearchBar } from "../../components/common/ListSearchBar";
import { LoadMoreFooter } from "../../components/common/LoadMoreFooter";
import { Breadcrumb } from "../../components/layout/Breadcrumb";
import { MATEMATICA_TOPICOS } from "../../config/navigation";
import { api } from "../../lib/api";
import { useUrlSearchQuery } from "../../lib/useUrlSearchQuery";
import type {
  ExamFacetOption,
  ExamQuestionFacets,
  ExamQuestionTagItem,
  QuestionDifficulty,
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

const TOPIC_LABELS: Record<string, string> = Object.fromEntries(
  MATEMATICA_TOPICOS.map((t) => [t.slug, t.label])
);

const FILTER_LABELS: Record<FilterKey, string> = {
  olympiad: "Olimpíada",
  year: "Ano",
  level: "Nível",
  phase: "Fase",
  topic: "Conteúdo",
  difficulty: "Dificuldade",
};

const EMPTY_FACETS: ExamQuestionFacets = {
  olympiads: [],
  years: [],
  levels: [],
  phases: [],
  topics: [],
  difficulties: [],
};

function parseParamList(raw: string | null): string[] {
  if (!raw) return [];
  const result: string[] = [];
  for (const part of raw.split(",")) {
    const trimmed = part.trim();
    if (trimmed && !result.includes(trimmed)) result.push(trimmed);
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
  sortFn: (
    a: { value: string; count: number },
    b: { value: string; count: number }
  ) => number
): Array<{ value: string; count: number }> {
  const map = new Map<string, number>();
  for (const opt of options) map.set(String(opt.value), opt.count);
  for (const sel of selected) {
    if (!map.has(sel)) map.set(sel, 0);
  }
  return Array.from(map.entries())
    .map(([value, count]) => ({ value, count }))
    .sort(sortFn);
}

export function OficiaisMistosPage() {
  const [searchParams, setSearchParams] = useSearchParams();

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
  const selectedTopics = useMemo(
    () => parseParamList(searchParams.get("topic")),
    [searchParams]
  );
  const selectedDifficulties = useMemo(
    () => parseParamList(searchParams.get("difficulty")),
    [searchParams]
  );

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
  const [totalCount, setTotalCount] = useState(0);
  const [facets, setFacets] = useState<ExamQuestionFacets>(EMPTY_FACETS);
  const [status, setStatus] = useState<"loading" | "ready" | "error">("loading");
  const [loadingMore, setLoadingMore] = useState(false);
  const [errorMessage, setErrorMessage] = useState("");

  useEffect(() => {
    let cancelled = false;
    setStatus("loading");
    setLoadingMore(false);
    setErrorMessage("");

    const params: Record<string, string> = {
      area: "matematica",
      limit: String(PAGE_STEP),
      skip: "0",
    };
    if (olympiadParam) params.olympiad = olympiadParam;
    if (yearParam) params.year = yearParam;
    if (levelParam) params.level = levelParam;
    if (phaseParam) params.phase = phaseParam;
    if (topicParam) params.topic = topicParam;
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
        }
        setStatus("ready");
      })
      .catch((err) => {
        if (cancelled) return;
        setErrorMessage(
          err instanceof Error
            ? err.message
            : "Não foi possível carregar as questões oficiais."
        );
        setStatus("error");
      });

    return () => {
      cancelled = true;
    };
  }, [
    olympiadParam,
    yearParam,
    levelParam,
    phaseParam,
    topicParam,
    difficultyParam,
    searchQuery,
  ]);

  async function handleLoadMore() {
    if (loadingMore || items.length >= totalCount) return;
    setLoadingMore(true);
    try {
      const params: Record<string, string> = {
        area: "matematica",
        limit: String(PAGE_STEP),
        skip: String(items.length),
      };
      if (olympiadParam) params.olympiad = olympiadParam;
      if (yearParam) params.year = yearParam;
      if (levelParam) params.level = levelParam;
      if (phaseParam) params.phase = phaseParam;
      if (topicParam) params.topic = topicParam;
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
          : "Não foi possível carregar mais questões oficiais."
      );
    } finally {
      setLoadingMore(false);
    }
  }

  function addFilterValue(key: FilterKey, value: string) {
    if (!value) return;
    const current = selectedByKey[key];
    if (current.includes(value)) return;
    const next = new URLSearchParams(searchParams);
    next.set(key, [...current, value].join(","));
    setSearchParams(next, { replace: true });
  }

  function removeFilterValue(key: FilterKey, value: string) {
    const nextValues = selectedByKey[key].filter((item) => item !== value);
    const next = new URLSearchParams(searchParams);
    if (nextValues.length > 0) {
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

  const hasFilters = Boolean(
    selectedOlympiads.length ||
      selectedYears.length ||
      selectedLevels.length ||
      selectedPhases.length ||
      selectedTopics.length ||
      selectedDifficulties.length ||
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
        key: "topic" as FilterKey,
        title: "Conteúdo",
        placeholder: "Selecionar conteúdo",
        options: mergeSelectedWithOptions(
          facets.topics,
          selectedTopics,
          (a, b) => (topicOrder.get(a.value) ?? 99) - (topicOrder.get(b.value) ?? 99)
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
    selectedTopics,
    selectedYears,
    selectedLevels,
    selectedPhases,
    selectedDifficulties,
  ]);

  const activeCategoryRows = useMemo(
    () =>
      facetGroups
        .filter((group) => selectedByKey[group.key].length > 0)
        .map((group) => ({
          key: group.key,
          title: group.title,
          values: selectedByKey[group.key].map((value) => ({
            value,
            label: formatOptionLabel(group.key, value),
          })),
        })),
    [facetGroups, selectedByKey]
  );

  return (
    <section
      className="view active editorial-section"
      aria-labelledby="oficiais-mistos-title"
    >
      <Breadcrumb
        items={[
          { label: "Início", to: "/" },
          { label: "Atividades", to: "/atividades" },
          { label: "Matemática", to: "/atividades/matematica" },
          { label: "Questões oficiais", to: "/atividades/matematica/oficiais" },
          { label: "Mistos oficiais" },
        ]}
      />

      <header className="page-intro">
        <span className="origin-badge origin-official">
          Acervo oficial · PDFs e gabaritos dos organizadores
        </span>
        <h1 id="oficiais-mistos-title">Questões Oficiais Mistas</h1>
        <p>
          Explore juntas todas as questões mapeadas de provas oficiais de
          Matemática e combine filtros de olimpíada, conteúdo, ano, nível, fase
          e dificuldade.
        </p>
      </header>

      <div
        className="faceted-filters"
        role="region"
        aria-label="Filtros de questões oficiais mistas"
      >
        <ListSearchBar
          id="oficiais-mistos-search"
          label="Pesquisar questões oficiais"
          placeholder="Pesquisar por tema, olimpíada, ano, nível ou nº da questão (ex: Cactus 2023 Q05, OMIF)..."
          value={searchInput}
          onChange={handleSearchChange}
          ariaLabel="Pesquisar questões oficiais mistas"
        />

        <div className="editorial-filter-bar cols-6">
          {facetGroups.map((group) => {
            const selected = selectedByKey[group.key];
            const availableOptions = group.options.filter(
              (opt) => !selected.includes(opt.value)
            );
            const selectId = `oficiais-misto-${group.key}`;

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
          <p>Carregando questões oficiais...</p>
        </div>
      )}

      {status === "error" && (
        <div className="state-band">
          <h2 className="state-heading">Não foi possível carregar agora</h2>
          <p>{errorMessage}</p>
          <div className="state-actions">
            <Link to="/olimpiadas/obmep/provas" className="btn-gold">
              <span>Ver provas antigas oficiais</span>
              <LuExternalLink className="inline-icon" aria-hidden="true" />
            </Link>
          </div>
        </div>
      )}

      {status === "ready" && items.length === 0 && (
        <div className="state-band">
          <h2 className="state-heading">Nenhuma questão encontrada com esses filtros</h2>
          <p>Ajuste ou limpe algum filtro ativo para ampliar os resultados.</p>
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
        <div className="mapped-questions-section">
          <p className="results-summary tabular-num">
            {totalCount > items.length
              ? `Mostrando ${items.length} de ${totalCount.toLocaleString("pt-BR")} questões oficiais`
              : `${totalCount.toLocaleString("pt-BR")} ${totalCount === 1 ? "questão oficial" : "questões oficiais"}`}
          </p>

          <ul className="mapped-question-list">
            {items.map((item) => (
              <li key={item._id} className="mapped-question-row">
                <div className="mapped-question-top">
                  <span className="mapped-question-code tabular-num">
                    {formatQuestionCode(item)}
                    {item.phase ? ` · ${item.phase}` : ""}
                    {item.topic ? ` · ${TOPIC_LABELS[item.topic] || item.topic}` : ""}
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
            itemLabelSingular="questão oficial"
            itemLabelPlural="questões oficiais"
            step={PAGE_STEP}
            loading={loadingMore}
            onLoadMore={() => {
              void handleLoadMore();
            }}
          />
        </div>
      )}

      <div className="back-wrap">
        <Link to="/atividades/matematica/oficiais" className="btn-back">
          <LuArrowLeft className="inline-icon" aria-hidden="true" />
          <span>Voltar para Questões oficiais</span>
        </Link>
      </div>
    </section>
  );
}
