import { useEffect, useMemo, useState } from "react";
import {
  LuArrowRight,
  LuAward,
  LuCompass,
  LuPause,
  LuPlay,
} from "react-icons/lu";
import { Link } from "react-router-dom";
import { ListSearchBar } from "../../components/common/ListSearchBar";
import { LoadMoreFooter } from "../../components/common/LoadMoreFooter";
import { Breadcrumb } from "../../components/layout/Breadcrumb";
import { useAuth } from "../../context/AuthContext";
import { STUDY_TRACKS } from "../../data/studyTracks";
import { matchesSearchTokens, tokenizeSearchQuery } from "../../lib/searchFilter";
import {
  collectStudyActivityDates,
  computeStreak,
  computeTrackStats,
  computeWeakAreas,
} from "../../lib/studyMetrics";

const PAGE_STEP = 10;

export function MinhasTrilhasPage() {
  const {
    user,
    questionProgress,
    videoProgress,
    trackProgress,
    studyActivityDates,
    simuladoHistory,
    togglePauseTrack,
  } = useAuth();
  const [searchQuery, setSearchQuery] = useState("");
  const [visibleTracksCount, setVisibleTracksCount] = useState(PAGE_STEP);
  const [visibleWeakCount, setVisibleWeakCount] = useState(PAGE_STEP);

  useEffect(() => {
    setVisibleTracksCount(PAGE_STEP);
  }, [searchQuery]);

  const dashboard = useMemo(() => {
    const startedTracks = trackProgress
      .map((entry) => {
        const track = STUDY_TRACKS.find((t) => t.id === entry.trackId);
        if (!track) return null;
        return computeTrackStats(track, entry);
      })
      .filter((item): item is NonNullable<typeof item> => item !== null)
      .sort((a, b) => {
        const order = { active: 0, paused: 1, completed: 2, not_started: 3 };
        if (order[a.status] !== order[b.status]) {
          return order[a.status] - order[b.status];
        }
        return (b.entry?.updatedAt || "").localeCompare(a.entry?.updatedAt || "");
      });

    const totalStepsDone = startedTracks.reduce(
      (acc, item) => acc + item.completedSteps,
      0
    );
    const totalModulesDone = startedTracks.reduce(
      (acc, item) => acc + item.completedModules,
      0
    );
    const activityDates = collectStudyActivityDates({
      questionProgress,
      videoProgress,
      trackProgress,
      extraDates: studyActivityDates,
      simuladoHistory,
    });
    const streak = computeStreak(activityDates);
    const weakAreas = computeWeakAreas({
      simuladoHistory,
      trackProgress,
      tracks: STUDY_TRACKS,
    });
    const quickResume =
      startedTracks.find((item) => item.status === "active" && item.nextStep) ||
      startedTracks.find((item) => item.nextStep) ||
      null;

    return {
      startedTracks,
      totalStepsDone,
      totalModulesDone,
      streak,
      weakAreas,
      quickResume,
      simuladoCount: simuladoHistory.length,
    };
  }, [
    questionProgress,
    videoProgress,
    trackProgress,
    studyActivityDates,
    simuladoHistory,
  ]);

  const filteredStartedTracks = useMemo(() => {
    const tokens = tokenizeSearchQuery(searchQuery);
    if (tokens.length === 0) return dashboard.startedTracks;
    return dashboard.startedTracks.filter((stats) =>
      matchesSearchTokens(tokens, [
        stats.track.title,
        stats.track.subtitle,
        stats.track.olympiad,
        stats.track.levelLabel,
        stats.nextStep?.title,
      ])
    );
  }, [dashboard.startedTracks, searchQuery]);

  const visibleStartedTracks = useMemo(
    () => filteredStartedTracks.slice(0, visibleTracksCount),
    [filteredStartedTracks, visibleTracksCount]
  );

  const visibleWeakAreas = useMemo(
    () => dashboard.weakAreas.slice(0, visibleWeakCount),
    [dashboard.weakAreas, visibleWeakCount]
  );

  return (
    <section
      className="view active editorial-section"
      aria-labelledby="minhas-trilhas-title"
    >
      <Breadcrumb
        items={[
          { label: "Início", to: "/" },
          { label: "Trilhas", to: "/trilhas" },
          { label: "Minhas trilhas" },
        ]}
      />

      <header className="page-intro">
        <h1 id="minhas-trilhas-title">Minhas Trilhas</h1>
        <p>
          Acompanhe seu percentual concluído, retome rapidamente a próxima etapa
          pendente e revise os pontos que precisam de mais atenção.
        </p>
      </header>

      <div
        className="paper-band trilhas-personal-band"
        role="region"
        aria-label="Resumo do seu progresso"
      >
        <div className="profile-stats-strip">
          <div className="profile-stat">
            <span className="profile-stat-value">
              {dashboard.startedTracks.length}
            </span>
            <span className="profile-stat-label">Trilhas iniciadas</span>
          </div>
          <div className="profile-stat">
            <span className="profile-stat-value">
              {dashboard.totalStepsDone}
            </span>
            <span className="profile-stat-label">Etapas concluídas</span>
          </div>
          <div className="profile-stat">
            <span className="profile-stat-value">
              {dashboard.totalModulesDone}
            </span>
            <span className="profile-stat-label">Módulos fechados</span>
          </div>
          <div className="profile-stat">
            <span className="profile-stat-value">
              {dashboard.streak.currentStreak}
            </span>
            <span className="profile-stat-label">
              {dashboard.streak.currentStreak === 1 ? "Dia seguido" : "Dias seguidos"}
            </span>
          </div>
        </div>

        <div className="trilhas-personal-actions">
          {user ? (
            <span className="trilhas-sync-caption">
              Progresso sincronizado com a sua conta.
            </span>
          ) : (
            <span className="trilhas-sync-caption">
              Progresso salvo neste navegador.{" "}
              <Link to="/entrar" className="paper-inline-link">
                Entre para sincronizar
              </Link>
            </span>
          )}
          <Link to="/trilhas/metas" className="paper-inline-link trilhas-meta-link">
            <LuAward aria-hidden="true" />
            Ver metas e selos
          </Link>
        </div>
      </div>

      {dashboard.quickResume && dashboard.quickResume.nextStep && (
        <section
          className="trilha-resume-strip"
          aria-labelledby="retomada-rapida-heading"
        >
          <div>
            <span className="trilha-resume-kicker">Retomada rápida</span>
            <h2 id="retomada-rapida-heading">
              {dashboard.quickResume.nextStep.title}
            </h2>
            <p>
              {dashboard.quickResume.track.title}
              {dashboard.quickResume.nextModule
                ? ` · ${dashboard.quickResume.nextModule.weekRange}`
                : ""}
            </p>
          </div>
          <Link
            to={dashboard.quickResume.nextStep.to}
            className="btn-gold"
          >
            Continuar agora
            <LuArrowRight aria-hidden="true" />
          </Link>
        </section>
      )}

      {dashboard.startedTracks.length === 0 ? (
        <section className="trilhas-empty-dark">
          <LuCompass className="trilhas-empty-icon" aria-hidden="true" />
          <h2>Você ainda não iniciou nenhuma trilha</h2>
          <p>
            Escolha uma competição no catálogo anual (OBMEP, Mandacaru, Canguru,
            OBM, OBA ou OBAFOG) para organizar seu ritmo semanal.
          </p>
          <Link to="/trilhas/todas" className="btn-gold">
            Escolher uma trilha
            <LuArrowRight aria-hidden="true" />
          </Link>
        </section>
      ) : (
        <section className="open-section" aria-labelledby="iniciadas-heading">
          <div className="trilhas-section-head">
            <h2 id="iniciadas-heading" className="section-heading">
              Trilhas em acompanhamento
            </h2>
            <Link to="/trilhas/todas" className="btn-exam-link trilhas-head-link">
              Adicionar ou editar trilhas
              <LuArrowRight aria-hidden="true" />
            </Link>
          </div>

          <ListSearchBar
            id="minhas-trilhas-search"
            label="Pesquisar minhas trilhas"
            placeholder="Pesquisar por nome da trilha, olimpíada ou próxima etapa..."
            value={searchQuery}
            onChange={setSearchQuery}
            ariaLabel="Pesquisar trilhas em acompanhamento"
          />

          {filteredStartedTracks.length === 0 ? (
            <div className="paper-band trilhas-empty-band">
              <h3>Nenhuma trilha encontrada para &ldquo;{searchQuery}&rdquo;</h3>
              <button
                type="button"
                className="btn-gold"
                onClick={() => setSearchQuery("")}
              >
                Limpar pesquisa
              </button>
            </div>
          ) : (
            <>
              <div className="trilhas-my-list">
                {visibleStartedTracks.map((stats) => (
              <article
                key={stats.track.id}
                className="trilha-my-row"
                data-my-track-id={stats.track.id}
              >
                <div className="trilha-my-top">
                  <div>
                    <div className="trilha-item-title-row">
                      <h3>{stats.track.title}</h3>
                      <span className={`trilha-status-tag is-${stats.status}`}>
                        {stats.status === "active"
                          ? "Em andamento"
                          : stats.status === "paused"
                            ? "Pausada"
                            : "Concluída"}
                      </span>
                    </div>
                    <p className="trilha-my-meta tabular-num">
                      {stats.completedModules}/{stats.totalModules} módulos ·{" "}
                      {stats.completedSteps}/{stats.totalSteps} etapas
                    </p>
                  </div>
                  <strong className="trilha-my-percent tabular-num">
                    {stats.percent}%
                  </strong>
                </div>

                <div
                  className="trilha-progress-track"
                  role="progressbar"
                  aria-valuenow={stats.percent}
                  aria-valuemin={0}
                  aria-valuemax={100}
                  aria-label={`Percentual concluído em ${stats.track.title}`}
                >
                  <div
                    className="trilha-progress-fill"
                    style={{ width: `${stats.percent}%` }}
                  />
                </div>

                <div className="trilha-my-actions">
                  {stats.nextStep ? (
                    <Link to={stats.nextStep.to} className="btn-gold">
                      Retomar: {stats.nextStep.title}
                      <LuArrowRight aria-hidden="true" />
                    </Link>
                  ) : (
                    <Link
                      to={`/trilhas/curso/${stats.track.id}`}
                      className="btn-gold"
                    >
                      Revisar curso
                      <LuArrowRight aria-hidden="true" />
                    </Link>
                  )}

                  {stats.status !== "completed" && (
                    <button
                      type="button"
                      className="btn-exam-secondary trilha-secondary-btn"
                      onClick={() => togglePauseTrack(stats.track.id)}
                    >
                      {stats.status === "paused" ? (
                        <>
                          <LuPlay aria-hidden="true" />
                          Retomar
                        </>
                      ) : (
                        <>
                          <LuPause aria-hidden="true" />
                          Pausar
                        </>
                      )}
                    </button>
                  )}

                  <Link
                    to={`/trilhas/curso/${stats.track.id}`}
                    className="btn-exam-link trilhas-head-link"
                  >
                    Abrir curso
                  </Link>
                </div>
              </article>
            ))}
          </div>

          <LoadMoreFooter
            shownCount={visibleStartedTracks.length}
            totalCount={filteredStartedTracks.length}
            itemLabelSingular="trilha"
            itemLabelPlural="trilhas"
            step={PAGE_STEP}
            onLoadMore={() => setVisibleTracksCount((prev) => prev + PAGE_STEP)}
          />
          </>
          )}
        </section>
      )}

      <section className="open-section" aria-labelledby="pontos-fracos-heading">
        <h2 id="pontos-fracos-heading" className="section-heading">
          Revisão de pontos fracos
        </h2>
        <p className="trilhas-section-desc">
          Gerada automaticamente a partir do aproveitamento em simulados salvos e
          das etapas pendentes das suas trilhas iniciadas.
        </p>

        {dashboard.weakAreas.length === 0 ? (
          <div className="paper-band trilhas-empty-band">
            <h3>Ainda não há pontos fracos registrados</h3>
            <p>
              Faça um simulado cronometrado ou inicie uma trilha para acompanhar
              quais conteúdos merecem revisão prioritária.
            </p>
            <div className="trilhas-empty-actions">
              <Link to="/atividades/simulados" className="btn-gold">
                Montar simulado
              </Link>
              <Link to="/trilhas/todas" className="paper-inline-link">
                Abrir catálogo de trilhas
              </Link>
            </div>
          </div>
        ) : (
          <>
            <ul className="trilhas-weak-list">
              {visibleWeakAreas.map((item) => (
                <li key={item.id} className="trilha-weak-row">
                  <div className="trilha-weak-copy">
                    <span className={`trilha-weak-source is-${item.source}`}>
                      {item.source === "simulado"
                        ? "Aproveitamento em simulado"
                        : "Etapa pendente na trilha"}
                    </span>
                    <h3>{item.label}</h3>
                    <p>{item.detail}</p>
                  </div>
                  <Link to={item.to} className="btn-exam-secondary trilha-secondary-btn">
                    {item.actionLabel}
                    <LuArrowRight aria-hidden="true" />
                  </Link>
                </li>
              ))}
            </ul>

            <LoadMoreFooter
              shownCount={visibleWeakAreas.length}
              totalCount={dashboard.weakAreas.length}
              itemLabelSingular="ponto de revisão"
              itemLabelPlural="pontos de revisão"
              step={PAGE_STEP}
              onLoadMore={() => setVisibleWeakCount((prev) => prev + PAGE_STEP)}
            />
          </>
        )}
      </section>
    </section>
  );
}
