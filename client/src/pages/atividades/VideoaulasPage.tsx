import { useEffect, useMemo, useState } from "react";
import {
  LuArrowLeft,
  LuBookmark,
  LuBookmarkCheck,
  LuCheck,
  LuClock,
  LuExternalLink,
  LuFilterX,
  LuPlay,
  LuX,
} from "react-icons/lu";
import { Link, useSearchParams } from "react-router-dom";
import { ListSearchBar } from "../../components/common/ListSearchBar";
import { LoadMoreFooter } from "../../components/common/LoadMoreFooter";
import { Breadcrumb } from "../../components/layout/Breadcrumb";
import { VideoPlayerEmbed } from "../../components/videos/VideoPlayerEmbed";
import { MATEMATICA_TOPICOS, OBA_TOPICOS } from "../../config/navigation";
import { useAuth } from "../../context/AuthContext";
import { api } from "../../lib/api";
import { useUrlSearchQuery } from "../../lib/useUrlSearchQuery";
import { getYouTubeEmbedInfo } from "../../lib/youtube";
import type {
  QuestionDifficulty,
  VideoDurationBucket,
  VideoFormat,
  VideoLessonItem,
  VideoPlatform,
} from "../../types";

const PLATFORM_LABELS: Record<VideoPlatform, string> = {
  "portal-obmep": "Portal da OBMEP",
  youtube: "YouTube",
  "khan-academy": "Khan Academy",
  outro: "Portal oficial",
};

const FORMAT_LABELS: Record<VideoFormat, string> = {
  aula: "Aula única",
  curso: "Curso completo",
};

const DIFFICULTY_LABELS: Record<QuestionDifficulty, string> = {
  facil: "Fácil",
  medio: "Média",
  dificil: "Difícil",
};

const DURATION_LABELS: Record<VideoDurationBucket, string> = {
  curta: "Curta (até 15 min)",
  media: "Média (16–45 min)",
  longa: "Longa (+45 min)",
};

const TOPIC_LABELS: Record<string, string> = Object.fromEntries([
  ...MATEMATICA_TOPICOS.map((t) => [t.slug, t.label]),
  ...OBA_TOPICOS.map((t) => [t.slug, t.shortLabel]),
]);

function formatTopicLabel(value: string): string {
  if (TOPIC_LABELS[value]) return TOPIC_LABELS[value];
  return value
    .replace(/[-_]+/g, " ")
    .replace(/^\w/, (ch) => ch.toUpperCase());
}

export function formatDuration(minutes: number): string {
  if (minutes < 60) return `${minutes} min`;
  const h = Math.floor(minutes / 60);
  const m = minutes % 60;
  return m === 0 ? `${h}h` : `${h}h ${m}min`;
}

const PAGE_STEP = 10;

type StatusView = "todas" | "salvas" | "assistidas" | "nao-assistidas";
type CatalogView = "catalogo" | "especificos";

export function VideoaulasPage() {
  const [searchParams, setSearchParams] = useSearchParams();
  const {
    user,
    videoProgress,
    videoSyncStatus,
    toggleVideoWatched,
    toggleVideoSaved,
    getVideoProgress,
  } = useAuth();

  const viewRaw = (searchParams.get("view") || "catalogo").trim().toLowerCase();
  const activeView: CatalogView = viewRaw === "especificos" ? "especificos" : "catalogo";

  const topic = (searchParams.get("topic") || "").trim();
  const difficulty = (searchParams.get("difficulty") || "").trim().toLowerCase();
  const platform = (searchParams.get("platform") || "").trim().toLowerCase();
  const format = (searchParams.get("format") || "").trim().toLowerCase();
  const duration = (searchParams.get("duration") || "").trim().toLowerCase();
  const statusViewRaw = (searchParams.get("status") || "todas").trim().toLowerCase();
  const statusView: StatusView =
    statusViewRaw === "salvas" ||
    statusViewRaw === "assistidas" ||
    statusViewRaw === "nao-assistidas"
      ? statusViewRaw
      : "todas";
  const {
    query: searchQuery,
    inputValue: searchInput,
    onInputChange: handleSearchChange,
    resetSearch,
  } = useUrlSearchQuery(searchParams, setSearchParams);

  const [items, setItems] = useState<VideoLessonItem[]>([]);
  const [availableTopics, setAvailableTopics] = useState<string[]>([]);
  const [visibleCount, setVisibleCount] = useState(PAGE_STEP);
  const [groupVisibleCounts, setGroupVisibleCounts] = useState<Record<string, number>>({});
  const [loadStatus, setLoadStatus] = useState<"loading" | "ready" | "error">(
    "loading"
  );
  const [errorMessage, setErrorMessage] = useState("");
  const [openPlayerIds, setOpenPlayerIds] = useState<Record<string, boolean>>({});
  const [selectedMathTopic, setSelectedMathTopic] = useState<string>(() => {
    const valid = MATEMATICA_TOPICOS.some((t) => t.slug === topic);
    return valid ? topic : "";
  });

  useEffect(() => {
    if (MATEMATICA_TOPICOS.some((t) => t.slug === topic)) {
      setSelectedMathTopic(topic);
    }
  }, [topic]);

  useEffect(() => {
    setVisibleCount(PAGE_STEP);
    setGroupVisibleCounts({});
  }, [
    activeView,
    topic,
    difficulty,
    platform,
    format,
    duration,
    statusView,
    selectedMathTopic,
    searchQuery,
  ]);

  useEffect(() => {
    let cancelled = false;
    setLoadStatus("loading");
    setErrorMessage("");

    const params: Record<string, string> = { limit: "60" };
    if (searchQuery) params.q = searchQuery;
    if (activeView === "catalogo") {
      if (topic) params.topic = topic;
      if (difficulty) params.difficulty = difficulty;
      if (platform) params.platform = platform;
      if (format) params.format = format;
      if (duration) params.duration = duration;
    } else {
      params.area = "matematica";
      if (selectedMathTopic) params.topic = selectedMathTopic;
    }

    api
      .getVideos(params)
      .then((res) => {
        if (cancelled) return;
        setItems(res.items);
        if (res.filters?.topics) {
          setAvailableTopics(res.filters.topics);
        }
        setLoadStatus("ready");
      })
      .catch((err) => {
        if (cancelled) return;
        setErrorMessage(
          err instanceof Error
            ? err.message
            : "Não foi possível carregar as videoaulas no momento."
        );
        setLoadStatus("error");
      });

    return () => {
      cancelled = true;
    };
  }, [
    activeView,
    topic,
    difficulty,
    platform,
    format,
    duration,
    selectedMathTopic,
    searchQuery,
  ]);

  const topicOptions = useMemo(() => {
    const base = [
      ...MATEMATICA_TOPICOS.map((t) => t.slug),
      "astronomia-base",
      "astronautica-base",
    ];
    const set = new Set([...base, ...availableTopics]);
    if (topic) set.add(topic);
    return Array.from(set);
  }, [availableTopics, topic]);

  const filteredItems = useMemo(() => {
    if (activeView === "especificos") return items;
    if (statusView === "todas") return items;
    return items.filter((item) => {
      const prog = getVideoProgress(item._id);
      if (statusView === "salvas") return Boolean(prog?.saved);
      if (statusView === "assistidas") return Boolean(prog?.watched);
      if (statusView === "nao-assistidas") return !prog?.watched;
      return true;
    });
  }, [activeView, items, statusView, getVideoProgress]);

  const visibleCatalogItems = useMemo(
    () => filteredItems.slice(0, visibleCount),
    [filteredItems, visibleCount]
  );

  const mathGroups = useMemo(() => {
    const topicsToShow = selectedMathTopic
      ? MATEMATICA_TOPICOS.filter((t) => t.slug === selectedMathTopic)
      : MATEMATICA_TOPICOS;

    let totalVideos = 0;
    const groups = topicsToShow.map((meta) => {
      const matching = items.filter((v) => v.topic === meta.slug);
      totalVideos += matching.length;
      const limit = groupVisibleCounts[meta.slug] ?? PAGE_STEP;
      return {
        meta,
        totalInGroup: matching.length,
        videos: matching.slice(0, limit),
      };
    });

    return {
      groups: searchQuery ? groups.filter((g) => g.totalInGroup > 0) : groups,
      totalVideos,
    };
  }, [items, selectedMathTopic, groupVisibleCounts, searchQuery]);

  const progressSummary = useMemo(() => {
    const watched = videoProgress.filter((v) => v.watched).length;
    const saved = videoProgress.filter((v) => v.saved).length;
    return { watched, saved };
  }, [videoProgress]);

  const hasFilters = Boolean(
    topic ||
      difficulty ||
      platform ||
      format ||
      duration ||
      statusView !== "todas" ||
      searchQuery
  );

  function setView(nextView: CatalogView) {
    const next = new URLSearchParams(searchParams);
    if (nextView === "catalogo") {
      next.delete("view");
    } else {
      next.set("view", "especificos");
    }
    setSearchParams(next, { replace: true });
  }

  function updateFilter(
    key: "topic" | "difficulty" | "platform" | "format" | "duration" | "status",
    value: string
  ) {
    const next = new URLSearchParams(searchParams);
    if (!value || (key === "status" && value === "todas")) {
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

  function togglePlayer(videoId: string) {
    setOpenPlayerIds((prev) => ({ ...prev, [videoId]: !prev[videoId] }));
  }

  function renderVideoItem(video: VideoLessonItem) {
    const prog = getVideoProgress(video._id);
    const isWatched = Boolean(prog?.watched);
    const isSaved = Boolean(prog?.saved);
    const embedInfo = getYouTubeEmbedInfo(video.url);
    const isPlayerOpen = Boolean(openPlayerIds[video._id]);

    return (
      <li
        key={video._id}
        className={`video-lesson-row${isWatched ? " is-watched" : ""}`}
        data-video-id={video._id}
      >
        <div className="video-lesson-meta">
          <span className="video-format-tag">
            {FORMAT_LABELS[video.format] || video.format}
          </span>
          <span className="meta-tag">
            {PLATFORM_LABELS[video.platform] || video.platform}
          </span>
          <span className="meta-tag">{formatTopicLabel(video.topic)}</span>
          <span className={`difficulty-tag diff-${video.difficulty}`}>
            {DIFFICULTY_LABELS[video.difficulty] || video.difficulty}
          </span>
          <span className="video-duration-tag tabular-num">
            <LuClock className="inline-icon" aria-hidden="true" />
            <span>{formatDuration(video.durationMinutes)}</span>
          </span>
        </div>

        <h2 className="video-lesson-title">{video.title}</h2>
        {video.description && (
          <p className="video-lesson-desc">{video.description}</p>
        )}

        <p className="video-author-credit">
          Fonte e crédito:{" "}
          {video.authorUrl ? (
            <a
              href={video.authorUrl}
              target="_blank"
              rel="noopener noreferrer"
              className="legal-inline-link"
            >
              {video.author}
            </a>
          ) : (
            <strong>{video.author}</strong>
          )}{" "}
          · {PLATFORM_LABELS[video.platform] || video.platform}
        </p>

        <div className="video-lesson-actions">
          {embedInfo && (
            <button
              type="button"
              className="btn-exam-primary"
              aria-expanded={isPlayerOpen}
              onClick={() => togglePlayer(video._id)}
            >
              {isPlayerOpen ? (
                <>
                  <LuX className="inline-icon" aria-hidden="true" />
                  <span>Ocultar player</span>
                </>
              ) : (
                <>
                  <LuPlay className="inline-icon" aria-hidden="true" />
                  <span>Assistir no site</span>
                </>
              )}
            </button>
          )}

          <a
            href={video.url}
            target="_blank"
            rel="noopener noreferrer"
            className={embedInfo ? "btn-exam-secondary" : "btn-exam-primary"}
          >
            {!embedInfo && <LuPlay className="inline-icon" aria-hidden="true" />}
            <span>
              {embedInfo
                ? "Abrir no YouTube"
                : video.format === "curso"
                  ? "Acessar curso oficial"
                  : "Assistir na plataforma"}
            </span>
            <LuExternalLink className="inline-icon" aria-hidden="true" />
          </a>

          <button
            type="button"
            className={`btn-video-toggle${isWatched ? " is-active-watched" : ""}`}
            aria-pressed={isWatched}
            onClick={() => toggleVideoWatched(video._id)}
          >
            <LuCheck className="inline-icon" aria-hidden="true" />
            <span>{isWatched ? "Assistida" : "Marcar assistida"}</span>
          </button>

          <button
            type="button"
            className={`btn-video-toggle${isSaved ? " is-active-saved" : ""}`}
            aria-pressed={isSaved}
            onClick={() => toggleVideoSaved(video._id)}
          >
            {isSaved ? (
              <LuBookmarkCheck className="inline-icon" aria-hidden="true" />
            ) : (
              <LuBookmark className="inline-icon" aria-hidden="true" />
            )}
            <span>{isSaved ? "Salva" : "Salvar"}</span>
          </button>
        </div>

        {embedInfo && isPlayerOpen && (
          <VideoPlayerEmbed
            title={video.title}
            author={video.author}
            authorUrl={video.authorUrl}
            sourceUrl={video.url}
            embed={embedInfo}
            onClose={() => togglePlayer(video._id)}
          />
        )}
      </li>
    );
  }

  return (
    <section
      className="view active editorial-section"
      aria-labelledby="videoaulas-title"
    >
      <Breadcrumb
        items={[
          { label: "Início", to: "/" },
          { label: "Atividades", to: "/atividades" },
          { label: "Videoaulas e cursos" },
        ]}
      />

      <header className="page-intro">
        <span className="origin-badge origin-official">
          Cursos públicos gratuitos · player oficial do YouTube e plataformas oficiais
        </span>
        <h1 id="videoaulas-title">Videoaulas e Cursos Gratuitos</h1>
        <p>
          Curadoria de playlists públicas do YouTube (com reprodução via player
          oficial) e portais educacionais gratuitos. Nenhum vídeo é hospedado
          pelo PreparOlímpia: todos os créditos e links apontam às fontes
          oficiais.
        </p>
      </header>

      <div
        className="video-view-tabs"
        role="tablist"
        aria-label="Modo de visualização de videoaulas"
      >
        <button
          type="button"
          role="tab"
          aria-selected={activeView === "catalogo"}
          className={`video-view-tab${activeView === "catalogo" ? " active" : ""}`}
          onClick={() => setView("catalogo")}
        >
          Catálogo geral
        </button>
        <button
          type="button"
          role="tab"
          aria-selected={activeView === "especificos"}
          className={`video-view-tab${activeView === "especificos" ? " active" : ""}`}
          onClick={() => setView("especificos")}
        >
          Conteúdos específicos (Matemática)
        </button>
      </div>

      <div
        className="question-progress-strip"
        role="region"
        aria-label="Resumo de videoaulas assistidas e salvas"
      >
        <div className="progress-metrics tabular-num">
          <div className="progress-metric">
            <span className="progress-metric-label">Assistidas</span>
            <strong
              className="progress-metric-value"
              data-testid="videos-watched-count"
            >
              {progressSummary.watched}
            </strong>
          </div>
          <div className="progress-metric">
            <span className="progress-metric-label">Salvas</span>
            <strong
              className="progress-metric-value"
              data-testid="videos-saved-count"
            >
              {progressSummary.saved}
            </strong>
          </div>
        </div>

        <div className="progress-strip-meta">
          <span className="progress-sync-note">
            {user ? (
              videoSyncStatus === "saving" ? (
                "Salvando na sua conta..."
              ) : videoSyncStatus === "error" ? (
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
        </div>
      </div>

      <ListSearchBar
        id="videos-catalog-search"
        label="Pesquisar videoaulas e cursos"
        placeholder="Pesquisar por título do curso, aula, assunto, autor ou plataforma (ex: geometria, Portal da OBMEP)..."
        value={searchInput}
        onChange={handleSearchChange}
        ariaLabel="Pesquisar videoaulas e cursos gratuitos"
      />

      {activeView === "catalogo" && (
        <>
          <div
            className="video-status-tabs"
            role="tablist"
            aria-label="Filtrar por status de visualização"
          >
            {(
              [
                ["todas", "Todas"],
                ["salvas", `Salvas (${progressSummary.saved})`],
                ["assistidas", `Assistidas (${progressSummary.watched})`],
                ["nao-assistidas", "Não assistidas"],
              ] as Array<[StatusView, string]>
            ).map(([value, label]) => (
              <button
                key={value}
                type="button"
                role="tab"
                aria-selected={statusView === value}
                className={`video-status-tab${statusView === value ? " active" : ""}`}
                onClick={() => updateFilter("status", value)}
              >
                {label}
              </button>
            ))}
          </div>

          <div
            className="editorial-filter-bar cols-5"
            role="region"
            aria-label="Filtros de videoaulas e cursos"
          >
            <div className="form-field">
              <label htmlFor="video-filter-topic">Conteúdo</label>
              <select
                id="video-filter-topic"
                value={topic}
                onChange={(e) => updateFilter("topic", e.target.value)}
              >
                <option value="">Todos</option>
                {topicOptions.map((opt) => (
                  <option key={opt} value={opt}>
                    {formatTopicLabel(opt)}
                  </option>
                ))}
              </select>
            </div>

            <div className="form-field">
              <label htmlFor="video-filter-difficulty">Dificuldade</label>
              <select
                id="video-filter-difficulty"
                value={difficulty}
                onChange={(e) => updateFilter("difficulty", e.target.value)}
              >
                <option value="">Todas</option>
                <option value="facil">Fácil</option>
                <option value="medio">Média</option>
                <option value="dificil">Difícil</option>
              </select>
            </div>

            <div className="form-field">
              <label htmlFor="video-filter-platform">Plataforma</label>
              <select
                id="video-filter-platform"
                value={platform}
                onChange={(e) => updateFilter("platform", e.target.value)}
              >
                <option value="">Todas</option>
                <option value="youtube">YouTube</option>
                <option value="portal-obmep">Portal da OBMEP</option>
                <option value="khan-academy">Khan Academy</option>
                <option value="outro">Portal oficial</option>
              </select>
            </div>

            <div className="form-field">
              <label htmlFor="video-filter-duration">Duração</label>
              <select
                id="video-filter-duration"
                value={duration}
                onChange={(e) => updateFilter("duration", e.target.value)}
              >
                <option value="">Qualquer</option>
                <option value="curta">{DURATION_LABELS.curta}</option>
                <option value="media">{DURATION_LABELS.media}</option>
                <option value="longa">{DURATION_LABELS.longa}</option>
              </select>
            </div>

            <div className="form-field">
              <label htmlFor="video-filter-format">Formato</label>
              <select
                id="video-filter-format"
                value={format}
                onChange={(e) => updateFilter("format", e.target.value)}
              >
                <option value="">Todos</option>
                <option value="aula">Aula única</option>
                <option value="curso">Curso completo</option>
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
        </>
      )}

      {activeView === "especificos" && (
        <nav
          className="topic-switcher"
          aria-label="Filtrar cursos por conteúdo específico de Matemática"
        >
          <button
            type="button"
            className={`topic-switcher-link${selectedMathTopic === "" ? " active" : ""}`}
            onClick={() => setSelectedMathTopic("")}
          >
            Todos os 6 conteúdos
          </button>
          {MATEMATICA_TOPICOS.map((t) => (
            <button
              key={t.slug}
              type="button"
              className={`topic-switcher-link${selectedMathTopic === t.slug ? " active" : ""}`}
              onClick={() => setSelectedMathTopic(t.slug)}
            >
              {t.label}
            </button>
          ))}
        </nav>
      )}

      {loadStatus === "loading" && (
        <div className="state-band" aria-live="polite">
          <p>Carregando videoaulas e cursos...</p>
        </div>
      )}

      {loadStatus === "error" && (
        <div className="state-band">
          <h2 className="state-heading">Catálogo de videoaulas indisponível</h2>
          <p>{errorMessage}</p>
          <div className="state-actions">
            <Link to="/atividades/matematica/conteudos" className="btn-gold">
              <span>Explorar conteúdos específicos</span>
            </Link>
          </div>
        </div>
      )}

      {loadStatus === "ready" && activeView === "catalogo" && filteredItems.length === 0 && (
        <div className="state-band">
          <h2 className="state-heading">
            {hasFilters
              ? "Nenhuma recomendação encontrada para esses filtros"
              : "Nenhuma videoaula publicada ainda"}
          </h2>
          <p>
            {statusView === "salvas"
              ? "Você ainda não salvou nenhuma aula. Use o botão Salvar para montar sua lista de revisão."
              : statusView === "assistidas"
                ? "Marque as aulas concluídas para acompanhar seu progresso por aqui."
                : "Ajuste ou limpe os filtros para ver mais aulas e cursos gratuitos."}
          </p>
          {hasFilters && (
            <div className="state-actions">
              <button type="button" className="btn-gold" onClick={clearFilters}>
                Limpar filtros
              </button>
            </div>
          )}
        </div>
      )}

      {loadStatus === "ready" && activeView === "catalogo" && filteredItems.length > 0 && (
        <div className="video-catalog-results">
          <p className="results-summary tabular-num">
            {filteredItems.length > visibleCatalogItems.length
              ? `Mostrando ${visibleCatalogItems.length} de ${filteredItems.length} recursos gratuitos`
              : `${filteredItems.length} ${
                  filteredItems.length === 1
                    ? "recurso gratuito encontrado"
                    : "recursos gratuitos encontrados"
                }`}
          </p>

          <ul className="video-lesson-list">
            {visibleCatalogItems.map((video) => renderVideoItem(video))}
          </ul>

          <LoadMoreFooter
            shownCount={visibleCatalogItems.length}
            totalCount={filteredItems.length}
            itemLabelSingular="recurso gratuito"
            itemLabelPlural="recursos gratuitos"
            step={PAGE_STEP}
            onLoadMore={() => setVisibleCount((prev) => prev + PAGE_STEP)}
          />
        </div>
      )}

      {loadStatus === "ready" && activeView === "especificos" && (
        <div className="video-specific-sections">
          {mathGroups.totalVideos === 0 && searchQuery ? (
            <div className="state-band">
              <h2 className="state-heading">
                Nenhum curso encontrado para &ldquo;{searchQuery}&rdquo;
              </h2>
              <p>Tente outro termo ou limpe a pesquisa para ver todos os conteúdos.</p>
              <div className="state-actions">
                <button
                  type="button"
                  className="btn-gold"
                  onClick={() => handleSearchChange("")}
                >
                  Limpar pesquisa
                </button>
              </div>
            </div>
          ) : (
            <>
              {mathGroups.groups.map(({ meta, videos, totalInGroup }) => (
                <section
                  key={meta.slug}
                  className="video-specific-group"
                  aria-labelledby={`video-topic-${meta.slug}`}
                >
                  <div className="video-specific-head">
                    <div>
                      <h2 id={`video-topic-${meta.slug}`} className="section-heading">
                        {meta.label}
                      </h2>
                      <p className="topic-videos-lead">{meta.description}</p>
                    </div>
                    <div className="video-specific-links">
                      <Link
                        to={`/atividades/matematica/mistos?topic=${meta.slug}`}
                        className="btn-exam-link"
                      >
                        Questões autorais
                      </Link>
                      <Link
                        to={`/atividades/matematica/conteudos/${meta.slug}`}
                        className="btn-exam-link"
                      >
                        Questões oficiais
                      </Link>
                    </div>
                  </div>

                  {videos.length > 0 ? (
                    <>
                      <ul className="video-lesson-list">
                        {videos.map((video) => renderVideoItem(video))}
                      </ul>
                      <LoadMoreFooter
                        shownCount={videos.length}
                        totalCount={totalInGroup}
                        itemLabelSingular="curso"
                        itemLabelPlural="cursos e videoaulas"
                        step={PAGE_STEP}
                        onLoadMore={() =>
                          setGroupVisibleCounts((prev) => ({
                            ...prev,
                            [meta.slug]: (prev[meta.slug] ?? PAGE_STEP) + PAGE_STEP,
                          }))
                        }
                      />
                    </>
                  ) : (
                    <p className="topic-videos-note">
                      Novos cursos gratuitos para {meta.label} serão adicionados em breve.
                    </p>
                  )}
                </section>
              ))}
            </>
          )}
        </div>
      )}

      <div className="back-wrap">
        <Link to="/atividades" className="btn-back">
          <LuArrowLeft className="inline-icon" aria-hidden="true" />
          <span>Voltar para Atividades</span>
        </Link>
      </div>
    </section>
  );
}
