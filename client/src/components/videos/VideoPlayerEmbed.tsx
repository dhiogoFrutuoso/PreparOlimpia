import { LuExternalLink, LuX } from "react-icons/lu";
import type { YouTubeEmbedInfo } from "../../lib/youtube";

interface VideoPlayerEmbedProps {
  title: string;
  author: string;
  authorUrl?: string;
  sourceUrl: string;
  embed: YouTubeEmbedInfo;
  onClose: () => void;
}

export function VideoPlayerEmbed({
  title,
  author,
  authorUrl,
  sourceUrl,
  embed,
  onClose,
}: VideoPlayerEmbedProps) {
  return (
    <div className="video-embed-box" role="region" aria-label={`Player oficial: ${title}`}>
      <div className="video-embed-ratio">
        <iframe
          src={embed.embedUrl}
          title={`${title} — ${author}`}
          loading="lazy"
          referrerPolicy="strict-origin-when-cross-origin"
          allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share"
          allowFullScreen
        />
      </div>
      <div className="video-embed-footer">
        <p className="video-embed-credit">
          Player oficial do YouTube ({embed.kind === "playlist" ? "playlist pública" : "vídeo público"}) ·{" "}
          Crédito:{" "}
          {authorUrl ? (
            <a
              href={authorUrl}
              target="_blank"
              rel="noopener noreferrer"
              className="legal-inline-link"
            >
              {author}
            </a>
          ) : (
            <strong>{author}</strong>
          )}
          . Caso o canal restrinja incorporação,{" "}
          <a
            href={sourceUrl}
            target="_blank"
            rel="noopener noreferrer"
            className="legal-inline-link"
          >
            assista direto no YouTube
            <LuExternalLink className="inline-icon" aria-hidden="true" />
          </a>
          .
        </p>
        <button
          type="button"
          className="btn-video-close-player"
          onClick={onClose}
        >
          <LuX className="inline-icon" aria-hidden="true" />
          <span>Fechar player</span>
        </button>
      </div>
    </div>
  );
}
