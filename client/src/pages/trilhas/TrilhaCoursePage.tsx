import { useMemo, useState } from "react";
import {
  LuArrowLeft,
  LuArrowRight,
  LuBookOpen,
  LuCheck,
  LuClock,
  LuPause,
  LuPlay,
  LuTarget,
  LuVideo,
} from "react-icons/lu";
import { Link, useParams } from "react-router-dom";
import { Breadcrumb } from "../../components/layout/Breadcrumb";
import { useAuth } from "../../context/AuthContext";
import {
  STUDY_STEP_KIND_LABELS,
  STUDY_TRACKS,
  getTrackAllStepIds,
} from "../../data/studyTracks";
import { computeTrackStats } from "../../lib/studyMetrics";
import type { StudyStepKind } from "../../types";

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

export function TrilhaCoursePage() {
  const { trackId = "" } = useParams();
  const {
    startTrack,
    togglePauseTrack,
    toggleTrackStep,
    getTrackProgress,
  } = useAuth();

  const track = useMemo(
    () => STUDY_TRACKS.find((t) => t.id === trackId || t.olympiad === trackId) || null,
    [trackId]
  );

  const [activeModuleIndex, setActiveModuleIndex] = useState(0);

  if (!track) {
    return (
      <section className="view active editorial-section">
        <Breadcrumb
          items={[
            { label: "Início", to: "/" },
            { label: "Trilhas", to: "/trilhas" },
            { label: "Curso não encontrado" },
          ]}
        />
        <header className="page-intro">
          <h1>Trilha não encontrada</h1>
          <p>A trilha solicitada não existe ou foi movida.</p>
        </header>
        <Link to="/trilhas/todas" className="btn-gold">
          Ver todas as trilhas
        </Link>
      </section>
    );
  }

  const entry = getTrackProgress(track.id);
  const stats = computeTrackStats(track, entry);
  const allStepIds = getTrackAllStepIds(track);
  const completedSet = new Set(entry?.completedStepIds || []);
  const safeIndex = Math.min(activeModuleIndex, track.modules.length - 1);
  const activeModule = track.modules[safeIndex];

  function handleStartOrResume() {
    if (!track) return;
    if (stats.status === "paused") {
      togglePauseTrack(track.id);
    } else {
      startTrack(track.id);
    }
  }

  return (
    <section
      className="view active lxp-course-page"
      data-track-id={track.id}
      data-track-status={stats.status}
      aria-labelledby="course-title"
    >
      <Breadcrumb
        items={[
          { label: "Início", to: "/" },
          { label: "Trilhas", to: "/trilhas" },
          { label: "Todas as trilhas", to: "/trilhas/todas" },
          { label: track.title },
        ]}
      />

      <header className="lxp-course-header">
        <div className="lxp-course-header-copy">
          <h1 id="course-title">{track.title}</h1>
          <p>{track.description}</p>
          <div className="course-row-meta tabular-num">
            <span>{track.modules.length} módulos</span>
            <span>{track.durationWeeks} semanas</span>
            <span>{track.levelLabel}</span>
            <span>{track.audience}</span>
          </div>
        </div>

        <div className="lxp-course-header-actions">
          {stats.status === "not_started" && (
            <button type="button" className="btn-gold" onClick={handleStartOrResume}>
              <LuPlay aria-hidden="true" />
              Iniciar trilha
            </button>
          )}
          {stats.status === "active" && (
            <button
              type="button"
              className="btn-outline-light"
              onClick={() => togglePauseTrack(track.id)}
            >
              <LuPause aria-hidden="true" />
              Pausar trilha
            </button>
          )}
          {stats.status === "paused" && (
            <button type="button" className="btn-gold" onClick={handleStartOrResume}>
              <LuPlay aria-hidden="true" />
              Retomar trilha
            </button>
          )}
          {stats.status === "completed" && (
            <span className="trilha-completed-pill">
              <LuCheck aria-hidden="true" />
              Curso concluído
            </span>
          )}
        </div>
      </header>

      <div className="lxp-course-progress">
        <div className="trilha-progress-label tabular-num">
          <span>
            {stats.completedSteps} de {stats.totalSteps} etapas concluídas
          </span>
          <strong>{stats.percent}%</strong>
        </div>
        <div
          className="trilha-progress-track"
          role="progressbar"
          aria-valuenow={stats.percent}
          aria-valuemin={0}
          aria-valuemax={100}
          aria-label={`Progresso em ${track.title}`}
        >
          <div className="trilha-progress-fill" style={{ width: `${stats.percent}%` }} />
        </div>
      </div>

      {/* Layout de curso estilo Ada Tech: índice de módulos à esquerda + módulo focado à direita */}
      <div className="lxp-course-layout">
        <nav className="lxp-course-modules-nav" aria-label="Módulos do curso">
          <h2 className="lxp-course-nav-title">Módulos</h2>
          <ol className="lxp-module-nav-list">
            {track.modules.map((mod, idx) => {
              const doneCount = mod.steps.filter((s) => completedSet.has(s.id)).length;
              const isDone = doneCount === mod.steps.length;
              const isCurrent = idx === safeIndex;

              return (
                <li key={mod.id}>
                  <button
                    type="button"
                    className={`lxp-module-nav-btn${isCurrent ? " is-active" : ""}${
                      isDone ? " is-done" : ""
                    }`}
                    onClick={() => setActiveModuleIndex(idx)}
                    aria-current={isCurrent ? "step" : undefined}
                  >
                    <span className="lxp-module-nav-meta tabular-num">
                      <span>Módulo {idx + 1}</span>
                      <span>
                        {doneCount}/{mod.steps.length}
                      </span>
                    </span>
                    <strong>{mod.title}</strong>
                    <span className="lxp-module-nav-weeks">{mod.weekRange}</span>
                  </button>
                </li>
              );
            })}
          </ol>
        </nav>

        <div className="lxp-course-stage">
          <div className="lxp-stage-head">
            <span className="trilha-module-week tabular-num">
              Módulo {safeIndex + 1} de {track.modules.length} · {activeModule.weekRange}
            </span>
            <h2>{activeModule.title}</h2>
            <p>{activeModule.summary}</p>
          </div>

          <ul className="trilha-steps-list">
            {activeModule.steps.map((step) => {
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
                    onClick={() => toggleTrackStep(track.id, step.id, allStepIds)}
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
                    <strong className="trilha-step-title">{step.title}</strong>
                    <p className="trilha-step-desc">{step.description}</p>
                  </div>

                  <Link to={step.to} className="trilha-step-link">
                    Abrir
                    <LuArrowRight aria-hidden="true" />
                  </Link>
                </li>
              );
            })}
          </ul>

          <div className="lxp-stage-footer">
            <button
              type="button"
              className="btn-outline-light"
              disabled={safeIndex === 0}
              onClick={() => setActiveModuleIndex((i) => Math.max(0, i - 1))}
            >
              <LuArrowLeft className="inline-icon" aria-hidden="true" />
              <span>Módulo anterior</span>
            </button>

            <button
              type="button"
              className="btn-gold"
              disabled={safeIndex === track.modules.length - 1}
              onClick={() =>
                setActiveModuleIndex((i) => Math.min(track.modules.length - 1, i + 1))
              }
            >
              <span>Próximo módulo</span>
              <LuArrowRight className="inline-icon" aria-hidden="true" />
            </button>
          </div>
        </div>
      </div>

      <div className="back-wrap left-aligned">
        <Link to="/trilhas/todas" className="btn-back">
          <LuArrowLeft className="inline-icon" aria-hidden="true" />
          <span>Voltar para todas as trilhas</span>
        </Link>
      </div>
    </section>
  );
}
