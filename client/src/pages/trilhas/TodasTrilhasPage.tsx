import { useMemo, useState } from "react";
import {
  LuArrowRight,
  LuBookOpen,
  LuCheck,
  LuChevronDown,
  LuChevronUp,
  LuClock,
  LuPause,
  LuPlay,
  LuTarget,
  LuVideo,
} from "react-icons/lu";
import { Link, useSearchParams } from "react-router-dom";
import { Breadcrumb } from "../../components/layout/Breadcrumb";
import { useAuth } from "../../context/AuthContext";
import {
  STUDY_STEP_KIND_LABELS,
  STUDY_TRACKS,
  getTrackAllStepIds,
} from "../../data/studyTracks";
import { computeTrackStats } from "../../lib/studyMetrics";
import type { StudyStepKind, StudyTrack } from "../../types";

type AreaFilter = "todas" | "matematica" | "astronomia";
type StatusFilter = "todas" | "active" | "paused" | "not_started" | "completed";

const STATUS_LABELS: Record<Exclude<StatusFilter, "todas">, string> = {
  not_started: "Não iniciada",
  active: "Em andamento",
  paused: "Pausada",
  completed: "Concluída",
};

function renderStepIcon(kind: StudyStepKind) {
  switch (kind) {
    case "teoria":
      return <LuBookOpen aria-hidden="true" />;
    case "videoaula":
      return <LuVideo aria-hidden="true" />;
    case "questoes":
      return <LuTarget aria-hidden="true" />;
    case "simulado":
      return <LuClock aria-hidden="true" />;
  }
}

export function TodasTrilhasPage() {
  const [searchParams, setSearchParams] = useSearchParams();
  const {
    user,
    trackProgress,
    trackSyncStatus,
    startTrack,
    togglePauseTrack,
    toggleTrackStep,
    getTrackProgress,
  } = useAuth();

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

  const [expandedTrackIds, setExpandedTrackIds] = useState<Record<string, boolean>>(() => {
    const initial = olympiadFilter
      ? STUDY_TRACKS.find((t) => t.olympiad === olympiadFilter)?.id
      : STUDY_TRACKS[0]?.id;
    return initial ? { [initial]: true } : {};
  });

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
    setSearchParams({}, { replace: true });
  }

  function toggleExpand(trackId: string) {
    setExpandedTrackIds((prev) => ({ ...prev, [trackId]: !prev[trackId] }));
  }

  const enrichedTracks = useMemo(() => {
    return STUDY_TRACKS.map((track) =>
      computeTrackStats(track, getTrackProgress(track.id))
    );
  }, [getTrackProgress]);

  const filteredTracks = useMemo(() => {
    return enrichedTracks.filter((item) => {
      if (areaFilter !== "todas" && item.track.area !== areaFilter) return false;
      if (olympiadFilter && item.track.olympiad !== olympiadFilter) return false;
      if (statusFilter !== "todas" && item.status !== statusFilter) return false;
      return true;
    });
  }, [enrichedTracks, areaFilter, olympiadFilter, statusFilter]);

  const totalStarted = trackProgress.length;
  const totalCompletedSteps = enrichedTracks.reduce(
    (acc, item) => acc + item.completedSteps,
    0
  );
  const totalAvailableSteps = enrichedTracks.reduce(
    (acc, item) => acc + item.totalSteps,
    0
  );

  function handleStartOrResume(track: StudyTrack, currentStatus: string) {
    if (currentStatus === "paused") {
      togglePauseTrack(track.id);
    } else {
      startTrack(track.id);
    }
    setExpandedTrackIds((prev) => ({ ...prev, [track.id]: true }));
  }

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
          Catálogo anual organizado em módulos semanais para OBMEP, Mandacaru,
          Canguru, OBM, OBA e OBAFOG. Inicie uma rota, pause quando precisar e
          marque cada etapa concluída.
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
                "Falha ao sincronizar; salvo neste navegador."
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

      <div className="editorial-filter-bar cols-3" role="search" aria-label="Filtrar trilhas">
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

      {(areaFilter !== "todas" || olympiadFilter || statusFilter !== "todas") && (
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
          <p>Ajuste os filtros acima para explorar todas as rotas anuais disponíveis.</p>
          <button type="button" className="btn-gold" onClick={clearFilters}>
            Mostrar todas as trilhas
          </button>
        </div>
      ) : (
        <div className="trilhas-catalog-list">
          {filteredTracks.map((stats, index) => {
            const { track, entry, status, completedSteps, totalSteps, percent } = stats;
            const isExpanded = Boolean(expandedTrackIds[track.id]);
            const allStepIds = getTrackAllStepIds(track);
            const completedSet = new Set(entry?.completedStepIds || []);
            const indexNum = String(index + 1).padStart(2, "0");

            return (
              <article
                key={track.id}
                className="trilha-item"
                data-track-id={track.id}
                data-track-status={status}
              >
                <div className="trilha-item-head">
                  <span className="trilha-item-index tabular-num" aria-hidden="true">
                    {indexNum}
                  </span>

                  <div className="trilha-item-copy">
                    <div className="trilha-item-title-row">
                      <h2>{track.title}</h2>
                      <span className={`trilha-status-tag is-${status}`}>
                        {STATUS_LABELS[status]}
                      </span>
                    </div>
                    <p className="trilha-item-subtitle">{track.subtitle}</p>
                    <p className="trilha-item-desc">{track.description}</p>
                    <div className="trilha-item-meta tabular-num">
                      <span>{track.durationWeeks} semanas</span>
                      <span>{track.modules.length} módulos</span>
                      <span>{track.levelLabel}</span>
                      <span>{track.audience}</span>
                    </div>
                  </div>
                </div>

                <div className="trilha-progress-row">
                  <div className="trilha-progress-label tabular-num">
                    <span>
                      {completedSteps} de {totalSteps} etapas concluídas
                    </span>
                    <strong>{percent}%</strong>
                  </div>
                  <div
                    className="trilha-progress-track"
                    role="progressbar"
                    aria-valuenow={percent}
                    aria-valuemin={0}
                    aria-valuemax={100}
                    aria-label={`Progresso em ${track.title}`}
                  >
                    <div
                      className="trilha-progress-fill"
                      style={{ width: `${percent}%` }}
                    />
                  </div>
                </div>

                <div className="trilha-item-actions">
                  {status === "not_started" && (
                    <button
                      type="button"
                      className="btn-gold"
                      onClick={() => handleStartOrResume(track, status)}
                    >
                      <LuPlay aria-hidden="true" />
                      Iniciar trilha
                    </button>
                  )}

                  {status === "active" && (
                    <button
                      type="button"
                      className="btn-exam-secondary trilha-secondary-btn"
                      onClick={() => togglePauseTrack(track.id)}
                    >
                      <LuPause aria-hidden="true" />
                      Pausar trilha
                    </button>
                  )}

                  {status === "paused" && (
                    <button
                      type="button"
                      className="btn-gold"
                      onClick={() => handleStartOrResume(track, status)}
                    >
                      <LuPlay aria-hidden="true" />
                      Retomar trilha
                    </button>
                  )}

                  {status === "completed" && (
                    <span className="trilha-completed-pill">
                      <LuCheck aria-hidden="true" />
                      Trilha finalizada
                    </span>
                  )}

                  {stats.nextStep && (
                    <Link
                      to={stats.nextStep.to}
                      className="btn-exam-secondary trilha-secondary-btn"
                    >
                      Próxima etapa
                      <LuArrowRight aria-hidden="true" />
                    </Link>
                  )}

                  <button
                    type="button"
                    className="trilha-expand-btn"
                    aria-expanded={isExpanded}
                    aria-controls={`modules-${track.id}`}
                    onClick={() => toggleExpand(track.id)}
                  >
                    {isExpanded ? (
                      <>
                        Ocultar módulos
                        <LuChevronUp aria-hidden="true" />
                      </>
                    ) : (
                      <>
                        Ver módulos ({track.modules.length})
                        <LuChevronDown aria-hidden="true" />
                      </>
                    )}
                  </button>
                </div>

                {isExpanded && (
                  <div
                    id={`modules-${track.id}`}
                    className="trilha-modules-list"
                  >
                    {track.modules.map((mod, modIndex) => {
                      const modDoneCount = mod.steps.filter((s) =>
                        completedSet.has(s.id)
                      ).length;
                      const modComplete = modDoneCount === mod.steps.length;

                      return (
                        <section
                          key={mod.id}
                          className={`trilha-module${modComplete ? " is-done" : ""}`}
                        >
                          <div className="trilha-module-head">
                            <div>
                              <span className="trilha-module-week tabular-num">
                                Módulo {modIndex + 1} · {mod.weekRange}
                              </span>
                              <h3>{mod.title}</h3>
                              <p>{mod.summary}</p>
                            </div>
                            <span className="trilha-module-counter tabular-num">
                              {modDoneCount}/{mod.steps.length}
                            </span>
                          </div>

                          <ul className="trilha-steps-list">
                            {mod.steps.map((step) => {
                              const done = completedSet.has(step.id);
                              return (
                                <li
                                  key={step.id}
                                  className={`trilha-step-row${done ? " is-checked" : ""}`}
                                  data-step-id={step.id}
                                >
                                  <button
                                    type="button"
                                    className={`trilha-step-check${done ? " is-checked" : ""}`}
                                    aria-pressed={done}
                                    aria-label={
                                      done
                                        ? `Desmarcar etapa: ${step.title}`
                                        : `Marcar etapa como concluída: ${step.title}`
                                    }
                                    onClick={() =>
                                      toggleTrackStep(track.id, step.id, allStepIds)
                                    }
                                  >
                                    {done && <LuCheck aria-hidden="true" />}
                                  </button>

                                  <div className="trilha-step-content">
                                    <div className="trilha-step-meta">
                                      <span className="trilha-step-kind">
                                        {renderStepIcon(step.kind)}
                                        {STUDY_STEP_KIND_LABELS[step.kind]}
                                      </span>
                                      <span className="trilha-step-time tabular-num">
                                        ~{step.estimatedMinutes} min
                                      </span>
                                    </div>
                                    <strong className="trilha-step-title">
                                      {step.title}
                                    </strong>
                                    <p className="trilha-step-desc">
                                      {step.description}
                                    </p>
                                  </div>

                                  <Link
                                    to={step.to}
                                    className="trilha-step-link"
                                  >
                                    Abrir
                                    <LuArrowRight aria-hidden="true" />
                                  </Link>
                                </li>
                              );
                            })}
                          </ul>
                        </section>
                      );
                    })}
                  </div>
                )}
              </article>
            );
          })}
        </div>
      )}
    </section>
  );
}
