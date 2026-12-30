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
import { Link, useParams, useSearchParams } from "react-router-dom";
import { ListSearchBar } from "../../components/common/ListSearchBar";
import { LoadMoreFooter } from "../../components/common/LoadMoreFooter";
import { Breadcrumb } from "../../components/layout/Breadcrumb";
import { OBA_SUBTOPIC_LABELS, OBA_TOPICOS } from "../../config/navigation";
import { api } from "../../lib/api";
import { useUrlSearchQuery } from "../../lib/useUrlSearchQuery";
import type {
  ExamFacetOption,
  ExamQuestionFacets,
  ExamQuestionTagItem,
  QuestionDifficulty,
} from "../../types";

type ObaFilterKey =
  | "area"
  | "topic"
  | "subtopic"
  | "level"
  | "year"
  | "difficulty";

const PAGE_STEP = 10;

const AREA_LABELS: Record<string, string> = {
  astronomia: "Astronomia",
  astronautica: "Astronáutica",
};

const DIFFICULTY_LABELS: Record<QuestionDifficulty, string> = {
  facil: "Fácil",
  medio: "Média",
  dificil: "Difícil",
};

const TOPIC_LABELS: Record<string, string> = Object.fromEntries(
  OBA_TOPICOS.map((t) => [t.slug, t.shortLabel])
);

const FILTER_LABELS: Record<ObaFilterKey, string> = {
  area: "Área",
  topic: "Categoria",
  subtopic: "Conteúdo",
  level: "Nível",
  year: "Ano",
  difficulty: "Dificuldade",
};

const EMPTY_FACETS: ExamQuestionFacets = {
  areas: [],
  olympiads: [],
  years: [],
  levels: [],
  phases: [],
  topics: [],
  subtopics: [],
  difficulties: [],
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

function formatOptionLabel(key: ObaFilterKey, value: string): string {
  if (key === "area") return AREA_LABELS[value] || value;
  if (key === "topic") return TOPIC_LABELS[value] || value;
  if (key === "subtopic") {
    return OBA_SUBTOPIC_LABELS[value] || value.replace(/-/g, " ");
  }
  if (key === "difficulty") {
    return DIFFICULTY_LABELS[value as QuestionDifficulty] || value;
  }
  return value;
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

export function ObaTopicPage() {
  const { slug } = useParams<{ slug: string }>();
  const [searchParams, setSearchParams] = useSearchParams();
  const topicMeta = OBA_TOPICOS.find((item) => item.slug === slug);

  const selectedAreas = useMemo(
    () => parseParamList(searchParams.get("area")).map((v) => v.toLowerCase()),
    [searchParams]
  );
  const selectedTopics = useMemo(() => {
    const rawTopic = searchParams.get("topic");
    if (rawTopic !== null) {
      return parseParamList(rawTopic);
    }
    return topicMeta ? [topicMeta.slug] : [];
  }, [searchParams, topicMeta]);
  const selectedSubtopics = useMemo(
    () => parseParamList(searchParams.get("subtopic")),
    [searchParams]
  );
  const selectedLevels = useMemo(
    () => parseParamList(searchParams.get("level")),
    [searchParams]
  );
  const selectedYears = useMemo(
    () => parseParamList(searchParams.get("year")),
    [searchParams]
  );
  const selectedDifficulties = useMemo(
    () => parseParamList(searchParams.get("difficulty")),
    [searchParams]
  );

  const selectedByKey: Record<ObaFilterKey, string[]> = useMemo(
    () => ({
      area: selectedAreas,
      topic: selectedTopics,
      subtopic: selectedSubtopics,
      level: selectedLevels,
      year: selectedYears,
      difficulty: selectedDifficulties,
    }),
    [
      selectedAreas,
      selectedTopics,
      selectedSubtopics,
      selectedLevels,
      selectedYears,
      selectedDifficulties,
    ]
  );

  const areaParam = selectedAreas.join(",");
  const topicParam = selectedTopics.join(",");
  const subtopicParam = selectedSubtopics.join(",");
  const levelParam = selectedLevels.join(",");
  const yearParam = selectedYears.join(",");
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
      olympiad: "oba",
      area: areaParam || "astronomia,astronautica",
      limit: String(PAGE_STEP),
      skip: "0",
    };
    if (topicParam) params.topic = topicParam;
    if (subtopicParam) params.subtopic = subtopicParam;
    if (levelParam) params.level = levelParam;
    if (yearParam) params.year = yearParam;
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
            areas: (res.filters.areas || []).map((value) => ({ value, count: 0 })),
            olympiads: res.filters.olympiads.map((value) => ({ value, count: 0 })),
            years: res.filters.years.map((value) => ({ value, count: 0 })),
            levels: res.filters.levels.map((value) => ({ value, count: 0 })),
            phases: (res.filters.phases || []).map((value) => ({ value, count: 0 })),
            topics: (res.filters.topics || []).map((value) => ({ value, count: 0 })),
            subtopics: (res.filters.subtopics || []).map((value) => ({
              value,
              count: 0,
            })),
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
            : "Não foi possível carregar os conteúdos mapeados da OBA."
        );
        setStatus("error");
      });

    return () => {
      cancelled = true;
    };
  }, [
    topicMeta,
    areaParam,
    topicParam,
    subtopicParam,
    levelParam,
    yearParam,
    difficultyParam,
    searchQuery,
  ]);

  async function handleLoadMore() {
    if (!topicMeta || loadingMore || items.length >= totalCount) return;
    setLoadingMore(true);
    try {
      const params: Record<string, string> = {
        olympiad: "oba",
        area: areaParam || "astronomia,astronautica",
        limit: String(PAGE_STEP),
        skip: String(items.length),
      };
      if (topicParam) params.topic = topicParam;
      if (subtopicParam) params.subtopic = subtopicParam;
      if (levelParam) params.level = levelParam;
      if (yearParam) params.year = yearParam;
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
          : "Não foi possível carregar mais conteúdos da OBA."
      );
    } finally {
      setLoadingMore(false);
    }
  }

  function addFilterValue(key: ObaFilterKey, value: string) {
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

  function removeFilterValue(key: ObaFilterKey, value: string) {
    const nextValues = selectedByKey[key].filter((item) => item !== value);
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
    selectedAreas.length ||
      selectedSubtopics.length ||
      selectedLevels.length ||
      selectedYears.length ||
      selectedDifficulties.length ||
      extraTopicFilter ||
      searchQuery
  );

  const facetGroups = useMemo(() => {
    const topicOrder = new Map(OBA_TOPICOS.map((t, i) => [t.slug, i]));
    const diffOrder = new Map([
      ["facil", 0],
      ["medio", 1],
      ["dificil", 2],
    ]);
    const areaOrder = new Map([
      ["astronomia", 0],
      ["astronautica", 1],
    ]);

    return [
      {
        key: "area" as ObaFilterKey,
        title: "Área",
        placeholder: "Selecionar área",
        options: mergeSelectedWithOptions(
          (facets.areas || []).filter(
            (opt) => opt.value === "astronomia" || opt.value === "astronautica"
          ),
          selectedAreas,
          (a, b) => (areaOrder.get(a.value) ?? 99) - (areaOrder.get(b.value) ?? 99)
        ),
      },
      {
        key: "topic" as ObaFilterKey,
        title: "Categoria",
        placeholder: "Selecionar categoria",
        options: mergeSelectedWithOptions(
          facets.topics,
          selectedTopics,
          (a, b) => (topicOrder.get(a.value) ?? 99) - (topicOrder.get(b.value) ?? 99)
        ),
      },
      {
        key: "subtopic" as ObaFilterKey,
        title: "Conteúdo específico",
        placeholder: "Selecionar subtópico",
        options: mergeSelectedWithOptions(
          facets.subtopics || [],
          selectedSubtopics,
          (a, b) =>
            formatOptionLabel("subtopic", a.value).localeCompare(
              formatOptionLabel("subtopic", b.value),
              "pt-BR"
            )
        ),
      },
      {
        key: "level" as ObaFilterKey,
        title: "Nível",
        placeholder: "Selecionar nível",
        options: mergeSelectedWithOptions(
          facets.levels,
          selectedLevels,
          (a, b) => a.value.localeCompare(b.value, "pt-BR", { numeric: true })
        ),
      },
      {
        key: "year" as ObaFilterKey,
        title: "Ano",
        placeholder: "Selecionar ano",
        options: mergeSelectedWithOptions(
          facets.years,
          selectedYears,
          (a, b) => Number(b.value) - Number(a.value)
        ),
      },
      {
        key: "difficulty" as ObaFilterKey,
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
    selectedAreas,
    selectedTopics,
    selectedSubtopics,
    selectedLevels,
    selectedYears,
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
      <section className="view active" aria-labelledby="oba-topico-not-found">
        <Breadcrumb
          items={[
            { label: "Início", to: "/" },
            { label: "Atividades", to: "/atividades" },
            { label: "Astronomia e Foguetes", to: "/atividades/astronomia" },
            { label: "OBA", to: "/atividades/astronomia/oba" },
            { label: "Não encontrado" },
          ]}
        />
        <header className="page-intro">
          <h1 id="oba-topico-not-found">Categoria não encontrada</h1>
          <p>Selecione uma das 6 categorias disponíveis da OBA.</p>
        </header>
        <div className="back-wrap">
          <Link to="/atividades/astronomia/oba" className="btn-back">
            <LuArrowLeft className="inline-icon" aria-hidden="true" />
            <span>Voltar para categorias da OBA</span>
          </Link>
        </div>
      </section>
    );
  }

  return (
    <section className="view active editorial-section" aria-labelledby="oba-topic-title">
      <Breadcrumb
        items={[
          { label: "Início", to: "/" },
          { label: "Atividades", to: "/atividades" },
          { label: "Astronomia e Foguetes", to: "/atividades/astronomia" },
          { label: "OBA", to: "/atividades/astronomia/oba" },
          { label: topicMeta.shortLabel },
        ]}
      />

      <header className="page-intro">
        <h1 id="oba-topic-title">{topicMeta.label}</h1>
        <p>{topicMeta.description}</p>
      </header>

      <nav className="topic-switcher" aria-label="Alternar categoria da OBA">
        {OBA_TOPICOS.map((topic) => (
          <Link
            key={topic.slug}
            to={`/atividades/astronomia/oba/${topic.slug}`}
            className={`topic-switcher-link${topic.slug === topicMeta.slug ? " active" : ""}`}
            aria-current={topic.slug === topicMeta.slug ? "page" : undefined}
          >
            {topic.shortLabel}
          </Link>
        ))}
      </nav>

      <div
        className="faceted-filters"
        role="region"
        aria-label="Filtros multifacetados da OBA"
      >
        <ListSearchBar
          id="oba-topic-search"
          label="Pesquisar conteúdos da OBA"
          placeholder="Pesquisar por tema, subtópico, nível, ano ou nº da questão (ex: eclipse, OBA 2024 Q02)..."
          value={searchInput}
          onChange={handleSearchChange}
          ariaLabel="Pesquisar conteúdos mapeados da OBA"
        />

        <div className="editorial-filter-bar cols-6">
          {facetGroups.map((group) => {
            const selected = selectedByKey[group.key];
            const availableOptions = group.options.filter(
              (opt) => !selected.includes(opt.value)
            );
            const selectId = `oba-filter-${group.key}`;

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
          <p>Carregando conteúdos mapeados da OBA...</p>
        </div>
      )}

      {status === "error" && (
        <div className="state-band">
          <h2 className="state-heading">Banco de dados ainda não conectado</h2>
          <p>{errorMessage}</p>
          <p className="state-hint">
            Configure <code>MONGODB_URI</code> em <code>server/.env</code> e
            execute <code>npm run seed</code> para carregar os tópicos mapeados
            da OBA.
          </p>
          <div className="state-actions">
            <Link to="/olimpiadas/oba/provas" className="btn-gold">
              <span>Ver provas antigas da OBA</span>
              <LuExternalLink className="inline-icon" aria-hidden="true" />
            </Link>
          </div>
        </div>
      )}

      {status === "ready" && items.length === 0 && (
        <div className="state-band">
          <h2 className="state-heading">
            {hasFilters
              ? "Nenhum item encontrado com esses filtros"
              : "Ainda não há itens mapeados nesta categoria"}
          </h2>
          <p>
            {hasFilters
              ? "Remova ou ajuste algum dos filtros ativos para ampliar os resultados."
              : "O mapeamento está em expansão contínua para novas edições."}
          </p>
          <div className="state-actions">
            {hasFilters ? (
              <button type="button" className="btn-gold" onClick={clearFilters}>
                Limpar filtros
              </button>
            ) : (
              <Link to="/olimpiadas/oba/provas" className="btn-gold">
                <span>Abrir provas antigas da OBA</span>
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
              ? `Mostrando ${items.length} de ${totalCount} tópicos mapeados`
              : `${totalCount} ${totalCount === 1 ? "tópico mapeado" : "tópicos mapeados"}`}
          </p>

          <ul className="mapped-question-list">
            {items.map((item) => (
              <li key={item._id} className="mapped-question-row">
                <div className="mapped-question-top">
                  <span className="mapped-question-code tabular-num">
                    OBA {item.year} • {item.level} •{" "}
                    {TOPIC_LABELS[item.topic] || item.topic}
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
                  <ul className="subtopic-list" aria-label="Subtópicos do edital">
                    {item.subtopics.map((sub) => (
                      <li key={sub}>
                        {OBA_SUBTOPIC_LABELS[sub] || sub.replace(/-/g, " ")}
                      </li>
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
                      <span>Resolução (PDF)</span>
                    </a>
                  )}

                  <Link
                    to={`/olimpiadas/oba/provas?year=${item.year}&level=${encodeURIComponent(item.level)}`}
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
            itemLabelSingular="tópico mapeado"
            itemLabelPlural="tópicos mapeados"
            step={PAGE_STEP}
            loading={loadingMore}
            onLoadMore={() => {
              void handleLoadMore();
            }}
          />
        </div>
      )}

      <div className="back-wrap">
        <Link to="/atividades/astronomia/oba" className="btn-back">
          <LuArrowLeft className="inline-icon" aria-hidden="true" />
          <span>Voltar para categorias da OBA</span>
        </Link>
      </div>
    </section>
  );
}
