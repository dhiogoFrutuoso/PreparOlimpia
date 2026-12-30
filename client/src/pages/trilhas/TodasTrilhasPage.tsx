import { useEffect, useMemo, useState } from "react";
import { Link, useSearchParams } from "react-router-dom";
import { ListSearchBar } from "../../components/common/ListSearchBar";
import { LoadMoreFooter } from "../../components/common/LoadMoreFooter";
import { Breadcrumb } from "../../components/layout/Breadcrumb";
import { TrackShowcaseCard } from "../../components/trilhas/TrackShowcaseCard";
import { useAuth } from "../../context/AuthContext";
import { STUDY_TRACKS } from "../../data/studyTracks";
import { matchesSearchTokens, tokenizeSearchQuery } from "../../lib/searchFilter";
import { computeTrackStats } from "../../lib/studyMetrics";
import { useUrlSearchQuery } from "../../lib/useUrlSearchQuery";

const PAGE_STEP = 10;

type AreaFilter = "todas" | "matematica" | "astronomia";
type StatusFilter = "todas" | "active" | "paused" | "not_started" | "completed";

export function TodasTrilhasPage() {
  const [searchParams, setSearchParams] = useSearchParams();
  const { user, trackProgress, trackSyncStatus, getTrackProgress } = useAuth();

  const areaParam = (searchParams.get("area") || "todas").toLowerCase();
  const areaFilter: AreaFilter =
    areaParam === "matematica" || areaParam === "astronomia" ? areaParam : "todas";
  const olympiadFilter = (searchParams.get("olympiad") || "").toLowerCase();
  const statusParam = (searchParams.get("status") || "todas").toLowerCase();
  const statusFilter: StatusFilter =
    statusParam === "active" ||
    statusParam === "paused" ||
    statusParam === "not_started" ||
    statusParam === "completed"
      ? statusParam
      : "todas";
  const {
    query: searchQuery,
    inputValue: searchInput,
    onInputChange: handleSearchChange,
    resetSearch,
  } = useUrlSearchQuery(searchParams, setSearchParams);
  const [visibleCount, setVisibleCount] = useState(PAGE_STEP);

  useEffect(() => {
    setVisibleCount(PAGE_STEP);
  }, [areaFilter, olympiadFilter, statusFilter, searchQuery]);

  function updateParam(key: string, value: string) {
    const next = new URLSearchParams(searchParams);
    if (!value || value === "todas") {
      next.delete(key);
    } else {
      next.set(key, value);
    }
    setSearchParams(next, { replace: true });
  }

  function clearFilters() {
    resetSearch();
    setSearchParams({}, { replace: true });
  }

  const enrichedTracks = useMemo(() => {
    return STUDY_TRACKS.map((track) =>
      computeTrackStats(track, getTrackProgress(track.id))
    );
  }, [getTrackProgress]);

  const filteredTracks = useMemo(() => {
    const tokens = tokenizeSearchQuery(searchQuery);
    return enrichedTracks.filter((item) => {
      if (areaFilter !== "todas" && item.track.area !== areaFilter) return false;
      if (olympiadFilter && item.track.olympiad !== olympiadFilter) return false;
      if (statusFilter !== "todas" && item.status !== statusFilter) return false;
      if (
        tokens.length > 0 &&
        !matchesSearchTokens(tokens, [
          item.track.title,
          item.track.subtitle,
          item.track.description,
          item.track.olympiad,
          item.track.area,
          item.track.levelLabel,
          item.track.audience,
          ...item.track.modules.flatMap((m) => [
            m.title,
            m.summary,
            ...m.steps.map((s) => s.title),
          ]),
        ])
      ) {
        return false;
      }
      return true;
    });
  }, [enrichedTracks, areaFilter, olympiadFilter, statusFilter, searchQuery]);

  const visibleTracks = useMemo(
    () => filteredTracks.slice(0, visibleCount),
    [filteredTracks, visibleCount]
  );

  const totalStarted = trackProgress.length;
  const totalCompletedSteps = enrichedTracks.reduce(
    (acc, item) => acc + item.completedSteps,
    0
  );
  const totalAvailableSteps = enrichedTracks.reduce(
    (acc, item) => acc + item.totalSteps,
    0
  );

  return (
    <section
      className="view active editorial-section"
      aria-labelledby="todas-trilhas-title"
    >
      <Breadcrumb
        items={[
          { label: "Início", to: "/" },
          { label: "Trilhas", to: "/trilhas" },
          { label: "Todas as trilhas" },
        ]}
      />

      <header className="page-intro">
        <h1 id="todas-trilhas-title">Todas as Trilhas</h1>
        <p>
          Escolha a trilha que deseja seguir. Cada card mostra a duração
          aproximada de estudo e abre o curso completo separado por módulos.
        </p>
      </header>

      <div
        className="question-progress-strip"
        role="region"
        aria-label="Resumo geral das trilhas"
      >
        <div className="progress-metrics tabular-num">
          <div className="progress-metric">
            <span className="progress-metric-label">Iniciadas</span>
            <strong
              className="progress-metric-value"
              data-testid="tracks-started-count"
            >
              {totalStarted}
            </strong>
          </div>
          <div className="progress-metric">
            <span className="progress-metric-label">Etapas concluídas</span>
            <strong
              className="progress-metric-value"
              data-testid="tracks-completed-steps"
            >
              {totalCompletedSteps}/{totalAvailableSteps}
            </strong>
          </div>
        </div>

        <div className="progress-strip-meta">
          <span className="progress-sync-note">
            {user ? (
              trackSyncStatus === "saving" ? (
                "Salvando na sua conta..."
              ) : trackSyncStatus === "error" ? (
                "Salvo neste navegador."
              ) : (
                "Sincronizado na sua conta."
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
          <div className="trilhas-strip-links">
            <Link to="/trilhas/minhas" className="paper-inline-link">
              Minhas trilhas
            </Link>
            <Link to="/trilhas/metas" className="paper-inline-link">
              Metas e selos
            </Link>
          </div>
        </div>
      </div>

      <ListSearchBar
        id="todas-trilhas-search"
        label="Pesquisar trilhas e cursos"
        placeholder="Pesquisar por nome da trilha, olimpíada, nível, módulo ou assunto..."
        value={searchInput}
        onChange={handleSearchChange}
        ariaLabel="Pesquisar trilhas de estudo"
      />

      <div className="editorial-filter-bar cols-3" role="region" aria-label="Filtrar trilhas">
        <div className="form-field">
          <label htmlFor="track-filter-area">Área</label>
          <select
            id="track-filter-area"
            value={areaFilter}
            onChange={(e) => updateParam("area", e.target.value)}
          >
            <option value="todas">Todas as áreas</option>
            <option value="matematica">Matemática</option>
            <option value="astronomia">Astronomia e Foguetes</option>
          </select>
        </div>

        <div className="form-field">
          <label htmlFor="track-filter-olympiad">Olimpíada</label>
          <select
            id="track-filter-olympiad"
            value={olympiadFilter}
            onChange={(e) => updateParam("olympiad", e.target.value)}
          >
            <option value="">Todas as olimpíadas</option>
            <option value="obmep">OBMEP</option>
            <option value="mandacaru">Mandacaru</option>
            <option value="canguru">Canguru</option>
            <option value="obm">OBM</option>
            <option value="oba">OBA</option>
            <option value="obafog">OBAFOG</option>
          </select>
        </div>

        <div className="form-field">
          <label htmlFor="track-filter-status">Status</label>
          <select
            id="track-filter-status"
            value={statusFilter}
            onChange={(e) => updateParam("status", e.target.value)}
          >
            <option value="todas">Todos os status</option>
            <option value="active">Em andamento</option>
            <option value="paused">Pausadas</option>
            <option value="not_started">Não iniciadas</option>
            <option value="completed">Concluídas</option>
          </select>
        </div>
      </div>

      {(areaFilter !== "todas" ||
        olympiadFilter ||
        statusFilter !== "todas" ||
        Boolean(searchQuery)) && (
        <div className="trilhas-active-filters">
          <button
            type="button"
            className="btn-filter-clear"
            onClick={clearFilters}
          >
            Limpar filtros
          </button>
          <span className="trilhas-filter-count tabular-num">
            {filteredTracks.length}{" "}
            {filteredTracks.length === 1 ? "trilha encontrada" : "trilhas encontradas"}
          </span>
        </div>
      )}

      {filteredTracks.length === 0 ? (
        <div className="paper-band trilhas-empty-band">
          <h2>Nenhuma trilha encontrada com esses filtros</h2>
          <p>Ajuste os filtros ou a pesquisa acima para ver todas as trilhas disponíveis.</p>
          <button type="button" className="btn-gold" onClick={clearFilters}>
            Mostrar todas as trilhas
          </button>
        </div>
      ) : (
        <>
          <div className="showcase-grid">
            {visibleTracks.map((stats) => (
              <TrackShowcaseCard key={stats.track.id} stats={stats} />
            ))}
          </div>

          <LoadMoreFooter
            shownCount={visibleTracks.length}
            totalCount={filteredTracks.length}
            itemLabelSingular="trilha"
            itemLabelPlural="trilhas"
            step={PAGE_STEP}
            onLoadMore={() => setVisibleCount((prev) => prev + PAGE_STEP)}
          />
        </>
      )}
    </section>
  );
}
