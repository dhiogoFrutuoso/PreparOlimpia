import { useMemo } from "react";
import { LuArrowRight } from "react-icons/lu";
import { Link } from "react-router-dom";
import { CategoryCard } from "../../components/common/CategoryCard";
import { Breadcrumb } from "../../components/layout/Breadcrumb";
import { TRILHAS_ITEMS } from "../../config/navigation";
import { useAuth } from "../../context/AuthContext";
import { STUDY_TRACKS } from "../../data/studyTracks";
import {
  collectStudyActivityDates,
  computeStreak,
  computeTrackStats,
  loadLocalSimuladoHistory,
} from "../../lib/studyMetrics";

export function TrilhasHubPage() {
  const { questionProgress, videoProgress, trackProgress, studyActivityDates } =
    useAuth();

  const summary = useMemo(() => {
    const simuladoHistory = loadLocalSimuladoHistory();
    const dates = collectStudyActivityDates({
      questionProgress,
      videoProgress,
      trackProgress,
      extraDates: studyActivityDates,
      simuladoHistory,
    });
    const streak = computeStreak(dates);
    const activeCount = trackProgress.filter((t) => t.status === "active").length;
    const completedSteps = STUDY_TRACKS.reduce((acc, track) => {
      const entry = trackProgress.find((t) => t.trackId === track.id);
      return acc + computeTrackStats(track, entry).completedSteps;
    }, 0);
    return {
      startedCount: trackProgress.length,
      activeCount,
      completedSteps,
      currentStreak: streak.currentStreak,
    };
  }, [questionProgress, videoProgress, trackProgress, studyActivityDates]);

  return (
    <section className="view active" aria-labelledby="trilhas-title">
      <Breadcrumb
        items={[{ label: "Início", to: "/" }, { label: "Trilhas de Estudo" }]}
      />

      <header className="page-intro">
        <h1 id="trilhas-title">Trilhas de Estudo</h1>
        <p>
          Planos anuais divididos em módulos e semanas para manter constância em
          OBMEP, Mandacaru, Canguru, OBM, OBA e OBAFOG, combinando guia teórico,
          videoaulas gratuitas, questões autorais e simulados.
        </p>
      </header>

      <div className="category-grid">
        {TRILHAS_ITEMS.map((item) => (
          <CategoryCard
            key={item.to}
            to={item.to}
            title={item.label}
            description={item.description}
            icon={item.icon}
            comingSoon={item.comingSoon}
          />
        ))}
      </div>

      <section
        className="question-progress-strip trilhas-hub-summary"
        aria-label="Resumo rápido de trilhas e sequência de estudos"
      >
        <div className="progress-metrics tabular-num">
          <div className="progress-metric">
            <span className="progress-metric-label">Trilhas disponíveis</span>
            <strong className="progress-metric-value">{STUDY_TRACKS.length}</strong>
          </div>
          <div className="progress-metric">
            <span className="progress-metric-label">Iniciadas</span>
            <strong className="progress-metric-value">{summary.startedCount}</strong>
          </div>
          <div className="progress-metric">
            <span className="progress-metric-label">Etapas concluídas</span>
            <strong className="progress-metric-value">{summary.completedSteps}</strong>
          </div>
          <div className="progress-metric">
            <span className="progress-metric-label">Sequência atual</span>
            <strong className="progress-metric-value">
              {summary.currentStreak} {summary.currentStreak === 1 ? "dia" : "dias"}
            </strong>
          </div>
        </div>

        <div className="progress-strip-meta">
          <Link to="/trilhas/todas" className="btn-gold">
            Explorar catálogo anual
            <LuArrowRight aria-hidden="true" />
          </Link>
        </div>
      </section>

      <section className="open-section">
        <h2 className="section-heading">Competições com trilha ativa</h2>
        <div className="tag-cloud">
          {STUDY_TRACKS.map((track) => (
            <Link
              key={track.id}
              to={`/trilhas/todas?olympiad=${track.olympiad}`}
              className="topic-chip"
            >
              {track.title.replace(" — Plano Anual", "").replace(" — Plano Prático", "")}
            </Link>
          ))}
        </div>
      </section>
    </section>
  );
}
