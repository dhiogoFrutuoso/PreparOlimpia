import { useEffect, useMemo, useState } from "react";
import {
  LuArrowLeft,
  LuChevronDown,
  LuExternalLink,
  LuFileCheck2,
  LuFileText,
  LuFilterX,
  LuLightbulb,
  LuSlidersHorizontal,
  LuX,
} from "react-icons/lu";
import { Link, useParams, useSearchParams } from "react-router-dom";
import { Breadcrumb } from "../../components/layout/Breadcrumb";
import { MATEMATICA_TOPICOS } from "../../config/navigation";
import { api } from "../../lib/api";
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

const OLYMPIAD_LABELS: Record<string, string> = {
  mandacaru: "Mandacaru",
  canguru: "Canguru",
  obmep: "OBMEP",
  obm: "OBM",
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
  const topicMeta = MATEMATICA_TOPICOS.find((item) => item.slug === slug);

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

  const [items, setItems] = useState<ExamQuestionTagItem[]>([]);
  const [totalCount, setTotalCount] = useState<number>(0);
  const [facets, setFacets] = useState<ExamQuestionFacets>(EMPTY_FACETS);
  const [status, setStatus] = useState<"loading" | "ready" | "error">("loading");
  const [errorMessage, setErrorMessage] = useState("");
  const [mobileFiltersOpen, setMobileFiltersOpen] = useState(false);

  useEffect(() => {
    if (!topicMeta) return;

    let cancelled = false;
    setStatus("loading");
    setErrorMessage("");

    const params: Record<string, string> = {};
    if (topicParam) params.topic = topicParam;
    if (olympiadParam) params.olympiad = olympiadParam;
    if (yearParam) params.year = yearParam;
    if (levelParam) params.level = levelParam;
    if (phaseParam) params.phase = phaseParam;
    if (difficultyParam) params.difficulty = difficultyParam;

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
  ]);

  function toggleFilterValue(key: FilterKey, value: string) {
    const current = selectedByKey[key];
    const exists = current.includes(value);
    const nextValues = exists
      ? current.filter((item) => item !== value)
      : [...current, value];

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
      extraTopicFilter
  );

  const activeChips = useMemo(() => {
    const chips: Array<{ key: FilterKey; value: string; label: string }> = [];
    const order: FilterKey[] = [
      "olympiad",
      "year",
      "level",
      "phase",
      "topic",
      "difficulty",
    ];
    for (const key of order) {
      for (const value of selectedByKey[key]) {
        chips.push({
          key,
          value,
          label: `${FILTER_LABELS[key]}: ${formatOptionLabel(key, value)}`,
        });
      }
    }
    return chips;
  }, [selectedByKey]);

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
        options: mergeSelectedWithOptions(
          facets.olympiads,
          selectedOlympiads,
          (a, b) => a.value.localeCompare(b.value, "pt-BR")
        ),
      },
      {
        key: "year" as FilterKey,
        title: "Ano",
        options: mergeSelectedWithOptions(
          facets.years,
          selectedYears,
          (a, b) => Number(b.value) - Number(a.value)
        ),
        compact: true,
      },
      {
        key: "level" as FilterKey,
        title: "Nível",
        options: mergeSelectedWithOptions(
          facets.levels,
          selectedLevels,
          (a, b) => a.value.localeCompare(b.value, "pt-BR", { numeric: true })
        ),
      },
      {
        key: "phase" as FilterKey,
        title: "Fase",
        options: mergeSelectedWithOptions(
          facets.phases,
          selectedPhases,
          (a, b) => a.value.localeCompare(b.value, "pt-BR", { numeric: true })
        ),
      },
      {
        key: "topic" as FilterKey,
        title: "Tema",
        options: mergeSelectedWithOptions(
          facets.topics,
          selectedTopics,
          (a, b) => (topicOrder.get(a.value) ?? 99) - (topicOrder.get(b.value) ?? 99)
        ),
      },
      {
        key: "difficulty" as FilterKey,
        title: "Dificuldade",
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

  const activeNonDefaultCount = activeChips.filter(
    (chip) => !(chip.key === "topic" && chip.value === topicMeta.slug && !extraTopicFilter)
  ).length;

  return (
    <section className="view active editorial-section" aria-labelledby="topic-title">
      <Breadcrumb
        items={[
          { label: "Início", to: "/" },
          { label: "Atividades", to: "/atividades" },
          { label: "Matemática", to: "/atividades/matematica" },
          { label: "Conteúdos específicos", to: "/atividades/matematica/conteudos" },
          { label: topicMeta.label },
        ]}
      />

      <header className="page-intro">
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

      <div
        className="faceted-filters"
        role="region"
        aria-label="Filtros multifacetados de questões"
      >
        <div className="faceted-filters-header">
          <button
            type="button"
            className="faceted-mobile-toggle"
            aria-expanded={mobileFiltersOpen}
            aria-controls="faceted-groups-panel"
            onClick={() => setMobileFiltersOpen((prev) => !prev)}
          >
            <LuSlidersHorizontal className="inline-icon" aria-hidden="true" />
            <span>
              Filtros
              {activeNonDefaultCount > 0 ? ` (${activeNonDefaultCount})` : ""}
            </span>
            <LuChevronDown
              className={`inline-icon chevron${mobileFiltersOpen ? " open" : ""}`}
              aria-hidden="true"
            />
          </button>

          <p className="faceted-filters-hint">
            Combine vários valores no mesmo filtro e cruze olimpíadas, anos, níveis,
            fases, temas e dificuldades.
          </p>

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

        {activeChips.length > 0 && (
          <div className="active-filter-chips" aria-label="Filtros ativos">
            {activeChips.map((chip) => (
              <button
                key={`${chip.key}:${chip.value}`}
                type="button"
                className="active-chip"
                onClick={() => toggleFilterValue(chip.key, chip.value)}
                aria-label={`Remover filtro ${chip.label}`}
              >
                <span>{chip.label}</span>
                <LuX className="inline-icon" aria-hidden="true" />
              </button>
            ))}
          </div>
        )}

        <div
          id="faceted-groups-panel"
          className={`faceted-groups${mobileFiltersOpen ? " open" : ""}`}
        >
          {facetGroups.map((group) => {
            const selected = selectedByKey[group.key];
            return (
              <fieldset
                key={group.key}
                className={`facet-group${group.compact ? " compact" : ""}`}
              >
                <legend className="facet-legend">
                  <span>{group.title}</span>
                  {selected.length > 0 && (
                    <span className="facet-selected-count tabular-num">
                      {selected.length}
                    </span>
                  )}
                </legend>

                {group.options.length === 0 ? (
                  <p className="facet-empty">Sem opções disponíveis</p>
                ) : (
                  <div className="facet-options">
                    {group.options.map((opt) => {
                      const isChecked = selected.includes(opt.value);
                      const label = formatOptionLabel(group.key, opt.value);
                      return (
                        <label
                          key={opt.value}
                          className={`facet-chip${isChecked ? " checked" : ""}${
                            opt.count === 0 && !isChecked ? " empty" : ""
                          }`}
                        >
                          <input
                            type="checkbox"
                            checked={isChecked}
                            onChange={() => toggleFilterValue(group.key, opt.value)}
                          />
                          <span className="facet-chip-label">{label}</span>
                          <span className="facet-chip-count tabular-num">
                            {opt.count}
                          </span>
                        </label>
                      );
                    })}
                  </div>
                )}
              </fieldset>
            );
          })}
        </div>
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
                      <span>Resolução (PDF)</span>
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
        </div>
      )}

      <div className="back-wrap">
        <Link to="/atividades/matematica/conteudos" className="btn-back">
          <LuArrowLeft className="inline-icon" aria-hidden="true" />
          <span>Voltar para Conteúdos específicos</span>
        </Link>
      </div>
    </section>
  );
}
