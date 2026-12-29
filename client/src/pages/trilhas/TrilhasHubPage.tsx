import { useMemo } from "react";
import { CategoryCard } from "../../components/common/CategoryCard";
import { Breadcrumb } from "../../components/layout/Breadcrumb";
import { TrackShowcaseCard } from "../../components/trilhas/TrackShowcaseCard";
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
  const {
    questionProgress,
    videoProgress,
    trackProgress,
    studyActivityDates,
    getTrackProgress,
  } = useAuth();

  const { summary, enrichedTracks } = useMemo(() => {
    const simuladoHistory = loadLocalSimuladoHistory();
    const dates = collectStudyActivityDates({
      questionProgress,
      videoProgress,
      trackProgress,
      extraDates: studyActivityDates,
      simuladoHistory,
    });
    const streak = computeStreak(dates);
    const enriched = STUDY_TRACKS.map((track) =>
      computeTrackStats(track, getTrackProgress(track.id))
    );
    const completedSteps = enriched.reduce(
      (acc, item) => acc + item.completedSteps,
      0
    );

    return {
      enrichedTracks: enriched,
      summary: {
        startedCount: trackProgress.length,
        completedSteps,
        currentStreak: streak.currentStreak,
      },
    };
  }, [questionProgress, videoProgress, trackProgress, studyActivityDates, getTrackProgress]);

  return (
    <section className="view active" aria-labelledby="trilhas-title">
      <Breadcrumb
        items={[{ label: "Início", to: "/" }, { label: "Trilhas de Estudo" }]}
      />

      <header className="page-intro">
        <h1 id="trilhas-title">Trilhas de Estudo</h1>
        <p>
          Escolha uma trilha abaixo para estudar no formato de curso por módulos,
          ou acompanhe seu painel pessoal e suas metas semanais.
        </p>
      </header>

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
      </section>

      <section className="section-block" aria-labelledby="trilhas-catalogo-heading">
        <h2 id="trilhas-catalogo-heading" className="section-heading">
          Escolha sua trilha
        </h2>
        <div className="showcase-grid">
          {enrichedTracks.map((stats) => (
            <TrackShowcaseCard key={stats.track.id} stats={stats} />
          ))}
        </div>
      </section>

      <section className="section-block" aria-labelledby="trilhas-atalhos-heading">
        <h2 id="trilhas-atalhos-heading" className="section-heading">
          Gestão e acompanhamento
        </h2>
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
      </section>
    </section>
  );
}
