import { useEffect, useMemo, useState, type FormEvent } from "react";
import {
  LuAward,
  LuCheck,
  LuFlame,
  LuLock,
  LuTarget,
} from "react-icons/lu";
import { Link } from "react-router-dom";
import { Breadcrumb } from "../../components/layout/Breadcrumb";
import { useAuth } from "../../context/AuthContext";
import { STUDY_TRACKS } from "../../data/studyTracks";
import {
  STUDY_TIMEZONE,
  collectStudyActivityDates,
  computeBadges,
  computeStreak,
  computeWeeklyProgress,
  formatShortDate,
  loadLocalSimuladoHistory,
} from "../../lib/studyMetrics";

export function MetasSelosPage() {
  const {
    user,
    questionProgress,
    videoProgress,
    trackProgress,
    studyGoals,
    studyActivityDates,
    trackSyncStatus,
    updateStudyGoals,
  } = useAuth();

  const [questionsTarget, setQuestionsTarget] = useState(
    studyGoals.weeklyQuestionsTarget
  );
  const [videosTarget, setVideosTarget] = useState(studyGoals.weeklyVideosTarget);
  const [modulesTarget, setModulesTarget] = useState(
    studyGoals.weeklyModulesTarget
  );
  const [feedback, setFeedback] = useState("");

  useEffect(() => {
    setQuestionsTarget(studyGoals.weeklyQuestionsTarget);
    setVideosTarget(studyGoals.weeklyVideosTarget);
    setModulesTarget(studyGoals.weeklyModulesTarget);
  }, [studyGoals]);

  const metrics = useMemo(() => {
    const simuladoHistory = loadLocalSimuladoHistory();
    const activityDates = collectStudyActivityDates({
      questionProgress,
      videoProgress,
      trackProgress,
      extraDates: studyActivityDates,
      simuladoHistory,
    });
    const streak = computeStreak(activityDates);
    const weekly = computeWeeklyProgress({
      goals: studyGoals,
      questionProgress,
      videoProgress,
      trackProgress,
      tracks: STUDY_TRACKS,
    });
    const badges = computeBadges({
      questionProgress,
      videoProgress,
      trackProgress,
      tracks: STUDY_TRACKS,
      simuladoHistory,
      streak,
    });
    const unlockedCount = badges.filter((b) => b.unlocked).length;

    return { streak, weekly, badges, unlockedCount };
  }, [
    questionProgress,
    videoProgress,
    trackProgress,
    studyGoals,
    studyActivityDates,
  ]);

  function handleSaveGoals(event: FormEvent) {
    event.preventDefault();
    updateStudyGoals({
      weeklyQuestionsTarget: Number(questionsTarget) || 1,
      weeklyVideosTarget: Number(videosTarget) || 1,
      weeklyModulesTarget: Number(modulesTarget) || 1,
    });
    setFeedback(
      user
        ? "Metas semanais salvas e sincronizadas na sua conta."
        : "Metas semanais salvas neste navegador."
    );
  }

  return (
    <section
      className="view active editorial-section"
      aria-labelledby="metas-selos-title"
    >
      <Breadcrumb
        items={[
          { label: "Início", to: "/" },
          { label: "Trilhas", to: "/trilhas" },
          { label: "Metas e selos" },
        ]}
      />

      <header className="page-intro">
        <h1 id="metas-selos-title">Metas e Selos</h1>
        <p>
          Configure objetivos semanais realistas, acompanhe sua sequência de dias
          estudados e desbloqueie selos pelo seu progresso real em questões,
          videoaulas, simulados e trilhas.
        </p>
      </header>

      <section
        className="paper-band streak-band"
        aria-labelledby="streak-heading"
      >
        <div className="streak-head">
          <div className="streak-title-group">
            <LuFlame className="streak-flame-icon" aria-hidden="true" />
            <div>
              <h2 id="streak-heading">Sequência de estudos</h2>
              <p>
                Contabilizada pelo fuso oficial <strong>{STUDY_TIMEZONE}</strong>{" "}
                (UTC−3) para evitar viradas de dia inconsistentes.
              </p>
            </div>
          </div>

          <div className="streak-numbers tabular-num">
            <div className="streak-stat">
              <strong data-testid="current-streak-value">
                {metrics.streak.currentStreak}
              </strong>
              <span>
                {metrics.streak.currentStreak === 1
                  ? "dia atual"
                  : "dias atuais"}
              </span>
            </div>
            <div className="streak-stat">
              <strong>{metrics.streak.longestStreak}</strong>
              <span>recorde</span>
            </div>
            <div className="streak-stat">
              <strong>{metrics.streak.totalStudyDays}</strong>
              <span>dias totais</span>
            </div>
          </div>
        </div>

        <div className="streak-week-grid" aria-label="Atividade nos últimos 7 dias">
          {metrics.streak.last7Days.map((day) => (
            <div
              key={day.dateKey}
              className={`streak-day-cell${day.active ? " is-active" : ""}${
                day.isToday ? " is-today" : ""
              }`}
              title={`${day.dayLabel}${day.active ? " — estudado" : " — sem registro"}`}
            >
              <span className="streak-day-weekday">{day.weekday}</span>
              <span className="streak-day-dot" aria-hidden="true">
                {day.active ? <LuCheck /> : null}
              </span>
              <span className="streak-day-date tabular-num">{day.dayLabel}</span>
            </div>
          ))}
        </div>

        <p className="streak-footnote">
          {metrics.streak.studiedToday
            ? "Você já registrou atividade hoje. Continue mantendo o ritmo."
            : "Resolva uma questão, assista a uma videoaula ou conclua uma etapa de trilha para registrar o dia de hoje."}
        </p>
      </section>

      <section className="open-section" aria-labelledby="metas-heading">
        <div className="trilhas-section-head">
          <div>
            <h2 id="metas-heading" className="section-heading">
              Metas semanais
            </h2>
            <p className="trilhas-section-desc tabular-num">
              Semana atual: {formatShortDate(metrics.weekly.weekStartKey)} a{" "}
              {formatShortDate(metrics.weekly.weekEndKey)} ({STUDY_TIMEZONE})
            </p>
          </div>
          <span className="progress-sync-note">
            {user
              ? trackSyncStatus === "saving"
                ? "Salvando..."
                : "Sincronizado na conta"
              : "Salvo no navegador"}
          </span>
        </div>

        <div className="metas-grid">
          <div className="metas-progress-list">
            <div className="metas-bar-block">
              <div className="metas-bar-head tabular-num">
                <span>Questões resolvidas na semana</span>
                <strong>
                  {metrics.weekly.questionsDone}/{metrics.weekly.questionsTarget}
                </strong>
              </div>
              <div
                className="trilha-progress-track"
                role="progressbar"
                aria-valuenow={metrics.weekly.questionsPercent}
                aria-valuemin={0}
                aria-valuemax={100}
              >
                <div
                  className="trilha-progress-fill"
                  style={{ width: `${metrics.weekly.questionsPercent}%` }}
                />
              </div>
            </div>

            <div className="metas-bar-block">
              <div className="metas-bar-head tabular-num">
                <span>Videoaulas assistidas na semana</span>
                <strong>
                  {metrics.weekly.videosDone}/{metrics.weekly.videosTarget}
                </strong>
              </div>
              <div
                className="trilha-progress-track"
                role="progressbar"
                aria-valuenow={metrics.weekly.videosPercent}
                aria-valuemin={0}
                aria-valuemax={100}
              >
                <div
                  className="trilha-progress-fill"
                  style={{ width: `${metrics.weekly.videosPercent}%` }}
                />
              </div>
            </div>

            <div className="metas-bar-block">
              <div className="metas-bar-head tabular-num">
                <span>Módulos concluídos na semana</span>
                <strong>
                  {metrics.weekly.modulesDone}/{metrics.weekly.modulesTarget}
                </strong>
              </div>
              <div
                className="trilha-progress-track"
                role="progressbar"
                aria-valuenow={metrics.weekly.modulesPercent}
                aria-valuemin={0}
                aria-valuemax={100}
              >
                <div
                  className="trilha-progress-fill"
                  style={{ width: `${metrics.weekly.modulesPercent}%` }}
                />
              </div>
            </div>
          </div>

          <form className="metas-form" onSubmit={handleSaveGoals}>
            <h3>
              <LuTarget aria-hidden="true" />
              Ajustar objetivos
            </h3>

            <div className="form-field">
              <label htmlFor="goal-questions">Questões por semana</label>
              <input
                id="goal-questions"
                type="number"
                min={1}
                max={200}
                value={questionsTarget}
                onChange={(e) => setQuestionsTarget(Number(e.target.value))}
              />
            </div>

            <div className="form-field">
              <label htmlFor="goal-videos">Videoaulas por semana</label>
              <input
                id="goal-videos"
                type="number"
                min={1}
                max={50}
                value={videosTarget}
                onChange={(e) => setVideosTarget(Number(e.target.value))}
              />
            </div>

            <div className="form-field">
              <label htmlFor="goal-modules">Módulos por semana</label>
              <input
                id="goal-modules"
                type="number"
                min={1}
                max={20}
                value={modulesTarget}
                onChange={(e) => setModulesTarget(Number(e.target.value))}
              />
            </div>

            <button type="submit" className="btn-gold">
              Salvar metas semanais
            </button>

            {feedback && (
              <p className="metas-feedback" role="status" aria-live="polite">
                {feedback}
              </p>
            )}
          </form>
        </div>
      </section>

      <section className="open-section" aria-labelledby="selos-heading">
        <div className="trilhas-section-head">
          <h2 id="selos-heading" className="section-heading">
            Selos e conquistas
          </h2>
          <span
            className="selos-counter tabular-num"
            data-testid="unlocked-badges-count"
          >
            {metrics.unlockedCount}/{metrics.badges.length} desbloqueados
          </span>
        </div>

        <ul className="selos-list">
          {metrics.badges.map((badge) => {
            const pct = Math.round((badge.current / badge.target) * 100);
            return (
              <li
                key={badge.id}
                className={`selo-item${badge.unlocked ? " is-unlocked" : ""}`}
                data-badge-id={badge.id}
                data-unlocked={badge.unlocked ? "true" : "false"}
              >
                <div className="selo-icon-wrap" aria-hidden="true">
                  {badge.unlocked ? <LuAward /> : <LuLock />}
                </div>
                <div className="selo-body">
                  <div className="selo-title-row">
                    <h3>{badge.title}</h3>
                    <span className="selo-status-label">
                      {badge.unlocked ? "Desbloqueado" : badge.criteria}
                    </span>
                  </div>
                  <p>{badge.description}</p>
                  <div className="selo-progress-row tabular-num">
                    <div className="selo-progress-track">
                      <div
                        className="selo-progress-fill"
                        style={{ width: `${pct}%` }}
                      />
                    </div>
                    <span>
                      {badge.current}/{badge.target}
                    </span>
                  </div>
                </div>
              </li>
            );
          })}
        </ul>

        {!user && (
          <p className="trilhas-guest-tip">
            Para manter seu histórico, sequência e selos em outros dispositivos,{" "}
            <Link to="/entrar" className="legal-inline-link">
              entre ou crie uma conta gratuita
            </Link>
            .
          </p>
        )}
      </section>
    </section>
  );
}
