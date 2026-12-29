import { LuArrowRight } from "react-icons/lu";
import { Link } from "react-router-dom";
import type { computeTrackStats } from "../../lib/studyMetrics";

type TrackStats = ReturnType<typeof computeTrackStats>;

const TRACK_OFFICIAL_LOGOS: Record<string, string> = {
  obmep: "/logos/obmep.png",
  mandacaru: "/logos/mandacaru.png",
  canguru: "/logos/canguru.webp",
  obm: "/logos/obm.png",
  oba: "/logos/oba.png",
  obafog: "/logos/obafog.png",
};

const STATUS_LABELS: Record<TrackStats["status"], string> = {
  not_started: "",
  active: "Em andamento",
  paused: "Pausada",
  completed: "Concluída",
};

export function formatTrackDuration(stats: TrackStats): string {
  const totalMinutes = stats.track.modules.reduce(
    (sum, mod) =>
      sum + mod.steps.reduce((stepSum, step) => stepSum + step.estimatedMinutes, 0),
    0
  );
  const hours = Math.floor(totalMinutes / 60);
  const mins = totalMinutes % 60;
  if (hours === 0) return `~${mins} min`;
  if (mins === 0) return `~${hours}h`;
  return `~${hours}h ${mins}min`;
}

export function TrackShowcaseCard({ stats }: { stats: TrackStats }) {
  const { track, status, completedSteps, totalSteps, percent } = stats;
  const logoSrc = TRACK_OFFICIAL_LOGOS[track.olympiad] || "/logos/obmep.png";
  const durationLabel = formatTrackDuration(stats);
  const isStarted = status !== "not_started";

  return (
    <article
      className="showcase-card"
      data-track-id={track.id}
      data-track-status={status}
    >
      <div className="showcase-card-media is-logo">
        <img
          src={logoSrc}
          alt={`Logo oficial — ${track.title}`}
        />
        {isStarted && (
          <span className={`showcase-card-status is-${status}`}>
            {STATUS_LABELS[status]}
          </span>
        )}
      </div>

      <div className="showcase-card-body">
        <header className="showcase-card-head">
          <h2>{track.title}</h2>
          <p className="showcase-card-kicker tabular-num">
            Duração aproximada: {durationLabel} · {track.durationWeeks} semanas ·{" "}
            {track.modules.length} módulos
          </p>
        </header>

        <div className="showcase-card-box">
          <p>{track.subtitle}</p>
          <p className="showcase-card-audience">
            {track.levelLabel} · {track.audience}
          </p>

          {isStarted && (
            <div className="showcase-card-progress">
              <div className="showcase-progress-meta tabular-num">
                <span>
                  {completedSteps}/{totalSteps} etapas concluídas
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
          )}
        </div>

        <div className="showcase-card-footer">
          <Link
            to={`/trilhas/curso/${track.id}`}
            className="showcase-card-btn"
          >
            <span>{isStarted ? "Continuar trilha" : "Abrir trilha"}</span>
            <LuArrowRight className="inline-icon" aria-hidden="true" />
          </Link>
        </div>
      </div>
    </article>
  );
}
