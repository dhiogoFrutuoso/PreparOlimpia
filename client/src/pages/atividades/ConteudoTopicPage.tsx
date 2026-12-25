import { useEffect, useState } from "react";
import {
  LuArrowLeft,
  LuExternalLink,
  LuFileCheck2,
  LuFileText,
  LuFilterX,
  LuLightbulb,
} from "react-icons/lu";
import { Link, useParams, useSearchParams } from "react-router-dom";
import { Breadcrumb } from "../../components/layout/Breadcrumb";
import { MATEMATICA_TOPICOS } from "../../config/navigation";
import { api } from "../../lib/api";
import type { ExamQuestionTagItem, QuestionDifficulty } from "../../types";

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

function formatQuestionCode(item: ExamQuestionTagItem): string {
  const olympiadName = OLYMPIAD_LABELS[item.olympiad] || item.olympiad.toUpperCase();
  const qNum = String(item.questionNumber).padStart(2, "0");
  return `${olympiadName} ${item.year} • ${item.level} • Q${qNum}`;
}

export function ConteudoTopicPage() {
  const { slug } = useParams<{ slug: string }>();
  const [searchParams, setSearchParams] = useSearchParams();
  const topicMeta = MATEMATICA_TOPICOS.find((item) => item.slug === slug);

  const olympiadFilter = searchParams.get("olympiad") || "";
  const levelFilter = searchParams.get("level") || "";
  const yearFilter = searchParams.get("year") || "";
  const difficultyFilter = searchParams.get("difficulty") || "";

  const [items, setItems] = useState<ExamQuestionTagItem[]>([]);
  const [availableOlympiads, setAvailableOlympiads] = useState<string[]>([]);
  const [availableLevels, setAvailableLevels] = useState<string[]>([]);
  const [availableYears, setAvailableYears] = useState<number[]>([]);
  const [status, setStatus] = useState<"loading" | "ready" | "error">("loading");
  const [errorMessage, setErrorMessage] = useState("");

  useEffect(() => {
    if (!topicMeta) return;

    let cancelled = false;
    setStatus("loading");
    setErrorMessage("");

    const params: Record<string, string> = { topic: topicMeta.slug };
    if (olympiadFilter) params.olympiad = olympiadFilter;
    if (levelFilter) params.level = levelFilter;
    if (yearFilter) params.year = yearFilter;
    if (difficultyFilter) params.difficulty = difficultyFilter;

    api
      .getExamQuestions(params)
      .then((res) => {
        if (cancelled) return;
        setItems(res.items);
        setAvailableOlympiads(res.filters.olympiads);
        setAvailableLevels(res.filters.levels);
        setAvailableYears(res.filters.years);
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
  }, [topicMeta, olympiadFilter, levelFilter, yearFilter, difficultyFilter]);

  function updateFilter(
    key: "olympiad" | "level" | "year" | "difficulty",
    value: string
  ) {
    const next = new URLSearchParams(searchParams);
    if (value) {
      next.set(key, value);
    } else {
      next.delete(key);
    }
    setSearchParams(next, { replace: true });
  }

  function clearFilters() {
    setSearchParams({}, { replace: true });
  }

  const hasFilters = Boolean(
    olympiadFilter || levelFilter || yearFilter || difficultyFilter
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
        className="editorial-filter-bar cols-4"
        role="region"
        aria-label="Filtros de questões por conteúdo"
      >
        <div className="form-field">
          <label htmlFor="topic-filter-olympiad">Olimpíada</label>
          <select
            id="topic-filter-olympiad"
            value={olympiadFilter}
            onChange={(e) => updateFilter("olympiad", e.target.value)}
          >
            <option value="">Todas</option>
            {(availableOlympiads.length > 0
              ? availableOlympiads
              : ["mandacaru", "canguru", "obmep", "obm", "oba", "obafog"]
            ).map((slugItem) => (
              <option key={slugItem} value={slugItem}>
                {OLYMPIAD_LABELS[slugItem] || slugItem.toUpperCase()}
              </option>
            ))}
          </select>
        </div>

        <div className="form-field">
          <label htmlFor="topic-filter-level">Nível</label>
          <select
            id="topic-filter-level"
            value={levelFilter}
            onChange={(e) => updateFilter("level", e.target.value)}
          >
            <option value="">Todos</option>
            {availableLevels.map((level) => (
              <option key={level} value={level}>
                {level}
              </option>
            ))}
          </select>
        </div>

        <div className="form-field">
          <label htmlFor="topic-filter-year">Ano</label>
          <select
            id="topic-filter-year"
            value={yearFilter}
            onChange={(e) => updateFilter("year", e.target.value)}
          >
            <option value="">Todos</option>
            {availableYears.map((year) => (
              <option key={year} value={String(year)}>
                {year}
              </option>
            ))}
          </select>
        </div>

        <div className="form-field">
          <label htmlFor="topic-filter-difficulty">Dificuldade</label>
          <select
            id="topic-filter-difficulty"
            value={difficultyFilter}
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
            mapeadas (lote piloto OBMEP 2023–2024).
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
              ? "Limpe ou ajuste os filtros para ver todas as questões deste conteúdo."
              : "O mapeamento começou pelo lote piloto da OBMEP 2023–2024 e está sendo expandido para os demais anos e olimpíadas."}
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
            {items.length} {items.length === 1 ? "questão mapeada" : "questões mapeadas"}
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
