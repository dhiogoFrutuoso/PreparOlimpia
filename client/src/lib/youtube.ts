export interface YouTubeEmbedInfo {
  embedUrl: string;
  kind: "video" | "playlist";
}

const VIDEO_ID_RE = /^[A-Za-z0-9_-]{11}$/;
const PLAYLIST_ID_RE = /^[A-Za-z0-9_-]{10,80}$/;

const ALLOWED_YT_HOSTS = new Set([
  "youtube.com",
  "www.youtube.com",
  "m.youtube.com",
  "youtu.be",
  "www.youtube-nocookie.com",
  "youtube-nocookie.com",
]);

/**
 * Extrai a URL oficial de incorporação (youtube-nocookie.com) apenas para
 * vídeos individuais ou playlists públicas do YouTube.
 * Retorna null para páginas de canal ou outras plataformas (Portal OBMEP, Khan Academy etc.),
 * que devem abrir diretamente na plataforma oficial.
 */
export function getYouTubeEmbedInfo(rawUrl: string): YouTubeEmbedInfo | null {
  try {
    const parsed = new URL(rawUrl);
    if (parsed.protocol !== "https:") return null;
    const host = parsed.hostname.toLowerCase();
    if (!ALLOWED_YT_HOSTS.has(host)) return null;

    const listParam = parsed.searchParams.get("list") || "";
    const validList = PLAYLIST_ID_RE.test(listParam) ? listParam : "";

    if (host === "youtu.be") {
      const videoId = parsed.pathname.replace(/^\/+/, "").split("/")[0] || "";
      if (!VIDEO_ID_RE.test(videoId)) return null;
      const suffix = validList ? `?list=${encodeURIComponent(validList)}&rel=0` : "?rel=0";
      return {
        embedUrl: `https://www.youtube-nocookie.com/embed/${encodeURIComponent(videoId)}${suffix}`,
        kind: "video",
      };
    }

    if (parsed.pathname === "/watch") {
      const videoId = parsed.searchParams.get("v") || "";
      if (VIDEO_ID_RE.test(videoId)) {
        const suffix = validList ? `?list=${encodeURIComponent(validList)}&rel=0` : "?rel=0";
        return {
          embedUrl: `https://www.youtube-nocookie.com/embed/${encodeURIComponent(videoId)}${suffix}`,
          kind: "video",
        };
      }
    }

    if (parsed.pathname === "/playlist" && validList) {
      return {
        embedUrl: `https://www.youtube-nocookie.com/embed/videoseries?list=${encodeURIComponent(validList)}&rel=0`,
        kind: "playlist",
      };
    }

    if (parsed.pathname.startsWith("/embed/")) {
      const rest = parsed.pathname.slice("/embed/".length);
      if (rest === "videoseries" && validList) {
        return {
          embedUrl: `https://www.youtube-nocookie.com/embed/videoseries?list=${encodeURIComponent(validList)}&rel=0`,
          kind: "playlist",
        };
      }
      if (VIDEO_ID_RE.test(rest)) {
        return {
          embedUrl: `https://www.youtube-nocookie.com/embed/${encodeURIComponent(rest)}?rel=0`,
          kind: "video",
        };
      }
    }

    return null;
  } catch {
    return null;
  }
}
