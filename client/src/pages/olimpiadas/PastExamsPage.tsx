import { useEffect, useMemo, useState } from "react";
import {
  LuArrowLeft,
  LuExternalLink,
  LuFileCheck2,
  LuFileText,
  LuFilterX,
  LuFlag,
  LuLightbulb,
} from "react-icons/lu";
import { Link, useParams, useSearchParams } from "react-router-dom";
import { ListSearchBar } from "../../components/common/ListSearchBar";
import { LoadMoreFooter } from "../../components/common/LoadMoreFooter";
import { Breadcrumb } from "../../components/layout/Breadcrumb";
import { api } from "../../lib/api";
import { useUrlSearchQuery } from "../../lib/useUrlSearchQuery";
import type { PastExamItem, PastExamOlympiadSlug } from "../../types";

const PAGE_STEP = 10;

interface OlympiadMeta {
  title: string;
  shortTitle: string;
  guideTo: string;
  officialPortalUrl: string;
  officialPortalLabel: string;
}

const OLYMPIAD_META: Record<PastExamOlympiadSlug, OlympiadMeta> = {
  mandacaru: {
    title: "Olimpíada Mandacaru de Matemática",
    shortTitle: "Mandacaru",
    guideTo: "/olimpiadas/mandacaru",
    officialPortalUrl: "https://olimpiadamandacaru.com.br/provas-anteriores/",
    officialPortalLabel: "Portal oficial da Mandacaru",
  },
  canguru: {
    title: "Olimpíada Canguru de Matemática",
    shortTitle: "Canguru",
    guideTo: "/olimpiadas/canguru",
    officialPortalUrl:
      "https://www.cangurudematematicabrasil.com.br/pt-br/o-concurso/provas-anteriores",
    officialPortalLabel: "Portal oficial do Canguru Brasil",
  },
  obmep: {
    title: "OBMEP",
    shortTitle: "OBMEP",
    guideTo: "/olimpiadas/obmep",
    officialPortalUrl: "https://www.obmep.org.br/provas.htm",
    officialPortalLabel: "Portal oficial da OBMEP (IMPA)",
  },
  obm: {
    title: "OBM",
    shortTitle: "OBM",
    guideTo: "/olimpiadas/obm",
    officialPortalUrl: "https://www.obm.org.br/como-se-preparar/provas-e-gabaritos/",
    officialPortalLabel: "Portal oficial da OBM",
  },
  cactus: {
    title: "Olimpíada Cactus de Matemática",
    shortTitle: "Cactus",
    guideTo: "/olimpiadas/cactus",
    officialPortalUrl: "https://associacaocactus.org.br/",
    officialPortalLabel: "Portal oficial da Associação Cactus",
  },
  omif: {
    title: "OMIF — Olimpíada de Matemática das Instituições Federais",
    shortTitle: "OMIF",
    guideTo: "/olimpiadas/omif",
    officialPortalUrl: "https://omif.com.br/estudo",
    officialPortalLabel: "Acervo oficial da OMIF",
  },
  oba: {
    title: "OBA — Astronomia e Astronáutica",
    shortTitle: "OBA",
    guideTo: "/olimpiadas/oba",
    officialPortalUrl: "https://site.oba.org.br/provas-e-gabaritos",
    officialPortalLabel: "Portal oficial da OBA",
  },
  obafog: {
    title: "OBAFOG — Olimpíada Brasileira de Foguetes",
    shortTitle: "OBAFOG",
    guideTo: "/olimpiadas/obafog",
    officialPortalUrl: "https://site.oba.org.br/regulamento-oba-e-obafog",
    officialPortalLabel: "Regulamentos oficiais da OBAFOG",
  },
};

function isValidSlug(value: string | undefined): value is PastExamOlympiadSlug {
  return Boolean(value && value in OLYMPIAD_META);
}

export function PastExamsPage() {
  const { slug } = useParams<{ slug: string }>();
  const [searchParams, setSearchParams] = useSearchParams();
  const validSlug = isValidSlug(slug) ? slug : null;
  const meta = validSlug ? OLYMPIAD_META[validSlug] : null;

  const yearFilter = searchParams.get("year") || "";
  const levelFilter = searchParams.get("level") || "";
  const phaseFilter = searchParams.get("phase") || "";
  const {
    query: searchQuery,
    inputValue: searchInput,
    onInputChange: handleSearchChange,
    resetSearch,
  } = useUrlSearchQuery(searchParams, setSearchParams);

  const [items, setItems] = useState<PastExamItem[]>([]);
  const [visibleCount, setVisibleCount] = useState(PAGE_STEP);
  const [availableYears, setAvailableYears] = useState<number[]>([]);
  const [availableLevels, setAvailableLevels] = useState<string[]>([]);
  const [availablePhases, setAvailablePhases] = useState<string[]>([]);
  const [status, setStatus] = useState<"loading" | "ready" | "error">("loading");
  const [errorMessage, setErrorMessage] = useState("");

  useEffect(() => {
    setVisibleCount(PAGE_STEP);
  }, [validSlug, yearFilter, levelFilter, phaseFilter, searchQuery]);

  useEffect(() => {
    if (!validSlug) return;

    let cancelled = false;
    setStatus("loading");
    setErrorMessage("");

    const params: Record<string, string> = {};
    if (yearFilter) params.year = yearFilter;
    if (levelFilter) params.level = levelFilter;
    if (phaseFilter) params.phase = phaseFilter;
    if (searchQuery) params.q = searchQuery;

    api
      .getOlympiadExams(validSlug, params)
      .then((res) => {
        if (cancelled) return;
        setItems(res.items);
        setAvailableYears(res.filters.years);
        setAvailableLevels(res.filters.levels);
        setAvailablePhases(res.filters.phases);
        setStatus("ready");
      })
      .catch((err) => {
        if (cancelled) return;
        setErrorMessage(
          err instanceof Error
            ? err.message
            : "Não foi possível carregar as provas antigas no momento."
        );
        setStatus("error");
      });

    return () => {
      cancelled = true;
    };
  }, [validSlug, yearFilter, levelFilter, phaseFilter, searchQuery]);

  const visibleItems = useMemo(
    () => items.slice(0, visibleCount),
    [items, visibleCount]
  );

  const groupedByYear = useMemo(() => {
    const groups = new Map<number, PastExamItem[]>();
    for (const exam of visibleItems) {
      const list = groups.get(exam.year) || [];
      list.push(exam);
      groups.set(exam.year, list);
    }
    return Array.from(groups.entries()).sort((a, b) => b[0] - a[0]);
  }, [visibleItems]);

  function updateFilter(key: "year" | "level" | "phase", value: string) {
    const next = new URLSearchParams(searchParams);
    if (value) {
      next.set(key, value);
    } else {
      next.delete(key);
    }
    setSearchParams(next, { replace: true });
  }

  function clearFilters() {
    resetSearch();
    setSearchParams({}, { replace: true });
  }

  const hasFilters = Boolean(yearFilter || levelFilter || phaseFilter || searchQuery);

  if (!validSlug || !meta) {
    return (
      <section className="view active" aria-labelledby="provas-not-found">
        <Breadcrumb
          items={[
            { label: "Início", to: "/" },
            { label: "Olimpíadas", to: "/olimpiadas" },
            { label: "Provas antigas" },
          ]}
        />
        <header className="page-intro">
          <h1 id="provas-not-found">Olimpíada não encontrada</h1>
          <p>Escolha uma competição válida para consultar as provas antigas.</p>
        </header>
        <div className="back-wrap">
          <Link to="/olimpiadas" className="btn-back">
            <LuArrowLeft className="inline-icon" aria-hidden="true" />
            <span>Voltar para Olimpíadas</span>
          </Link>
        </div>
      </section>
    );
  }

  return (
    <section className="view active editorial-section" aria-labelledby="provas-title">
      <Breadcrumb
        items={[
          { label: "Início", to: "/" },
          { label: "Olimpíadas", to: "/olimpiadas" },
          { label: meta.shortTitle, to: meta.guideTo },
          { label: "Provas antigas" },
        ]}
      />

      <header className="page-intro page-intro-split">
        <div>
          <h1 id="provas-title">
            {validSlug === "obafog"
              ? `Regulamentos e materiais — ${meta.shortTitle}`
              : `Provas antigas — ${meta.shortTitle}`}
          </h1>
          <p>
            {validSlug === "obafog"
              ? "A OBAFOG é uma competição prática de lançamento de foguetes. Confira os regulamentos oficiais de cada modelo e o tutorial resumido em ordem decrescente."
              : "Edições organizadas em ordem decrescente com links diretos para os arquivos oficiais (prova, gabarito e resolução quando disponível)."}
          </p>
        </div>
        <a
          href={meta.officialPortalUrl}
          target="_blank"
          rel="noopener noreferrer"
          className="btn-outline-light portal-direct-link"
        >
          <span>{meta.officialPortalLabel}</span>
          <LuExternalLink className="inline-icon" aria-hidden="true" />
        </a>
      </header>

      <ListSearchBar
        id="past-exams-search"
        label="Pesquisar provas e edições"
        placeholder={`Pesquisar por ano, edição, fase ou nível da ${meta.shortTitle} (ex: 2025, 2ª Fase, Nível 2)...`}
        value={searchInput}
        onChange={handleSearchChange}
        ariaLabel={`Pesquisar provas antigas da ${meta.shortTitle}`}
      />

      <div className="editorial-filter-bar" role="region" aria-label="Filtros de provas">
        <div className="form-field">
          <label htmlFor="exam-filter-year">Ano</label>
          <select
            id="exam-filter-year"
            value={yearFilter}
            onChange={(e) => updateFilter("year", e.target.value)}
          >
            <option value="">Todos os anos</option>
            {availableYears.map((year) => (
              <option key={year} value={String(year)}>
                {year}
              </option>
            ))}
          </select>
        </div>

        <div className="form-field">
          <label htmlFor="exam-filter-level">Nível</label>
          <select
            id="exam-filter-level"
            value={levelFilter}
            onChange={(e) => updateFilter("level", e.target.value)}
          >
            <option value="">Todos os níveis</option>
            {availableLevels.map((level) => (
              <option key={level} value={level}>
                {level}
              </option>
            ))}
          </select>
        </div>

        <div className="form-field">
          <label htmlFor="exam-filter-phase">Fase</label>
          <select
            id="exam-filter-phase"
            value={phaseFilter}
            onChange={(e) => updateFilter("phase", e.target.value)}
          >
            <option value="">Todas as fases</option>
            {availablePhases.map((phase) => (
              <option key={phase} value={phase}>
                {phase}
              </option>
            ))}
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
          <p>Carregando edições oficiais...</p>
        </div>
      )}

      {status === "error" && (
        <div className="state-band">
          <h2 className="state-heading">Acervo do banco indisponível no momento</h2>
          <p>{errorMessage}</p>
          <p className="state-hint">
            Tente atualizar a página em alguns instantes. Enquanto isso, você pode acessar o portal oficial diretamente abaixo.
          </p>
          <div className="state-actions">
            <a
              href={meta.officialPortalUrl}
              target="_blank"
              rel="noopener noreferrer"
              className="btn-gold"
            >
              <span>Abrir {meta.officialPortalLabel}</span>
              <LuExternalLink className="inline-icon" aria-hidden="true" />
            </a>
          </div>
        </div>
      )}

      {status === "ready" && items.length === 0 && (
        <div className="state-band">
          <h2 className="state-heading">
            {hasFilters
              ? "Nenhuma prova encontrada para esses filtros"
              : "Nenhuma edição cadastrada ainda para esta olimpíada"}
          </h2>
          <p>
            {hasFilters
              ? "Tente alterar o ano, nível ou fase selecionados."
              : "Os links diretos desta competição ainda estão sendo catalogados no banco. Você já pode consultar o acervo completo no portal oficial."}
          </p>
          <div className="state-actions">
            {hasFilters ? (
              <button type="button" className="btn-gold" onClick={clearFilters}>
                Limpar filtros
              </button>
            ) : (
              <a
                href={meta.officialPortalUrl}
                target="_blank"
                rel="noopener noreferrer"
                className="btn-gold"
              >
                <span>Abrir {meta.officialPortalLabel}</span>
                <LuExternalLink className="inline-icon" aria-hidden="true" />
              </a>
            )}
          </div>
        </div>
      )}

      {status === "ready" && groupedByYear.length > 0 && (
        <div className="exam-years-list">
          <p className="results-summary tabular-num">
            {items.length > visibleItems.length
              ? `Mostrando ${visibleItems.length} de ${items.length} provas oficiais`
              : `${items.length} ${items.length === 1 ? "prova oficial" : "provas oficiais"}`}
          </p>
          {groupedByYear.map(([year, exams]) => {
            const edition = exams.find((e) => e.edition)?.edition;
            return (
              <section key={year} className="exam-year-group" aria-label={`Edição ${year}`}>
                <div className="exam-year-header">
                  <h2 className="tabular-num">{year}</h2>
                  {edition && <span className="exam-edition-label">{edition}</span>}
                  <span className="exam-count-label">
                    {exams.length} {exams.length === 1 ? "arquivo" : "arquivos"}
                  </span>
                </div>

                <ul className="exam-rows">
                  {exams.map((exam) => (
                    <li key={exam._id} className="exam-row">
                      <div className="exam-row-info">
                        <strong>
                          {exam.phase} · {exam.level}
                          {exam.variant ? ` · ${exam.variant}` : ""}
                        </strong>
                        <span className="exam-row-source">
                          Fonte oficial:{" "}
                          <a
                            href={exam.officialPortalUrl}
                            target="_blank"
                            rel="noopener noreferrer"
                          >
                            {meta.shortTitle}
                          </a>
                        </span>
                      </div>

                      <div className="exam-row-actions">
                        <a
                          href={exam.examPdfUrl}
                          target="_blank"
                          rel="noopener noreferrer"
                          className="btn-exam-primary"
                        >
                          <LuFileText className="inline-icon" aria-hidden="true" />
                          <span>
                            {exam.phase === "Regulamento"
                              ? "Regulamento (PDF)"
                              : exam.phase === "Guia / Tutorial"
                                ? "Tutorial (PDF)"
                                : "Prova (PDF)"}
                          </span>
                        </a>

                        {exam.answerKeyUrl && (
                          <a
                            href={exam.answerKeyUrl}
                            target="_blank"
                            rel="noopener noreferrer"
                            className="btn-exam-secondary"
                          >
                            <LuFileCheck2 className="inline-icon" aria-hidden="true" />
                            <span>Gabarito (PDF)</span>
                          </a>
                        )}

                        {exam.solutionUrl && (
                          <a
                            href={exam.solutionUrl}
                            target="_blank"
                            rel="noopener noreferrer"
                            className="btn-exam-secondary"
                          >
                            <LuLightbulb className="inline-icon" aria-hidden="true" />
                            <span>
                              {/youtu\.?be/i.test(exam.solutionUrl)
                                ? "Resolução (Vídeo)"
                                : "Resolução (PDF)"}
                            </span>
                          </a>
                        )}

                        <Link
                          to={`/contato?${new URLSearchParams({
                            subject: "link-quebrado",
                            context: `Prova: ${meta.shortTitle} ${exam.year} · ${exam.phase} · ${exam.level}${exam.variant ? ` · ${exam.variant}` : ""} (ID: ${exam._id})`,
                          }).toString()}`}
                          className="btn-report-subtle exam-report-link"
                          title="Reportar link quebrado ou solicitar remoção (takedown)"
                        >
                          <LuFlag className="inline-icon" aria-hidden="true" />
                          <span>Reportar</span>
                        </Link>
                      </div>
                    </li>
                  ))}
                </ul>
              </section>
            );
          })}

          <LoadMoreFooter
            shownCount={visibleItems.length}
            totalCount={items.length}
            itemLabelSingular="prova oficial"
            itemLabelPlural="provas oficiais"
            step={PAGE_STEP}
            onLoadMore={() => setVisibleCount((prev) => prev + PAGE_STEP)}
          />
        </div>
      )}

      <div className="back-wrap">
        <Link to={meta.guideTo} className="btn-back">
          <LuArrowLeft className="inline-icon" aria-hidden="true" />
          <span>Voltar para o guia da {meta.shortTitle}</span>
        </Link>
      </div>
    </section>
  );
}
