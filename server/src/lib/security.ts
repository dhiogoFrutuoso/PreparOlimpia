import crypto from "node:crypto";
import { env } from "../config/env.js";

const CONTROL_CHARS_REGEX = /[\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F]/g;
const HTML_COMMENT_REGEX = /<!--[\s\S]*?-->/g;
const NESTED_OPEN_TAG_REGEX = /(<[a-z/][^<>]*)<[^<>]*>/gi;
const SCRIPT_STYLE_BLOCK_REGEX =
  /<\s*(script|style)\b[^>]*>[\s\S]*?<\s*\/\s*\1\s*>/gi;
const DANGEROUS_URI_SCHEME_REGEX = /\b(?:javascript|vbscript)\s*:|\bdata\s*:\s*text\/html\b/gi;
const UNCLOSED_HTML_TAG_REGEX = /<\s*\/?\s*[a-z][a-z0-9:-]*\b[^>]*$/i;

const DANGEROUS_MATH_TAGS_PATTERN =
  "script|style|iframe|object|embed|applet|svg|math|link|meta|base|template|noscript|frame|frameset|body|head|html|img|video|audio|source|details|marquee|a|form|input|button|textarea|select|div|span|p|br|hr|b|i|u|s|strong|em|h[1-6]|ul|ol|li|table|thead|tbody|tr|td|th|pre|code";

const MATH_HTML_TAG_REGEX = new RegExp(
  `<\\s*\\/?\\s*(?:${DANGEROUS_MATH_TAGS_PATTERN})(?:\\s+(?:[^<>"']|"[^"]*"|'[^']*')*|\\s*\\/?)>`,
  "gi"
);

const MATH_EVENT_HANDLER_TAG_REGEX =
  /<\s*[a-z][a-z0-9:-]*\b[^>]*\bon[a-z]+\s*=[^>]*>/gi;

const MATH_UNCLOSED_DANGEROUS_TAG_REGEX =
  /<\s*\/?\s*(?:script|style|iframe|object|embed|applet|svg|math|img|video|audio|details|marquee|body|link|meta|form|input)\b[^\n$]*/gi;

export function generateOpaqueToken(bytes = 32): string {
  return crypto.randomBytes(bytes).toString("base64url");
}

export function hashOpaqueToken(rawToken: string): string {
  return crypto.createHash("sha256").update(rawToken).digest("hex");
}

export function normalizeOrigin(raw: string): string {
  return raw.trim().replace(/\/+$/, "");
}

export function isAllowedOrigin(origin: string | undefined): boolean {
  if (!origin) return false;
  return env.clientOrigins.includes(normalizeOrigin(origin));
}

export function sanitizeText(value: string): string {
  // Remove caracteres de controle, comentários HTML, blocos <script>/<style>,
  // tags aninhadas/não fechadas e esquemas perigosos (javascript:, vbscript:, data:text/html).
  let current = value.replace(CONTROL_CHARS_REGEX, "");

  for (let pass = 0; pass < 10; pass += 1) {
    const next = current
      .replace(HTML_COMMENT_REGEX, "")
      .replace(NESTED_OPEN_TAG_REGEX, "$1")
      .replace(SCRIPT_STYLE_BLOCK_REGEX, "")
      .replace(/<[^>]*>/g, "")
      .replace(UNCLOSED_HTML_TAG_REGEX, "")
      .replace(DANGEROUS_URI_SCHEME_REGEX, "");

    if (next === current) break;
    current = next;
  }

  return current.replace(/[ \t]{2,}/g, " ").trim();
}

export function sanitizeMathContent(value: string): string {
  // Preserva desigualdades matemáticas (ex.: $x < 5$, $y > 2$, $a<b$ e $c>d$),
  // removendo caracteres de controle, blocos script/style, tags HTML/SVG/MathML,
  // elementos com event handlers (on*=) e esquemas URI perigosos de forma iterativa.
  let current = value.replace(CONTROL_CHARS_REGEX, "");

  for (let pass = 0; pass < 10; pass += 1) {
    const next = current
      .replace(HTML_COMMENT_REGEX, "")
      .replace(NESTED_OPEN_TAG_REGEX, "$1")
      .replace(SCRIPT_STYLE_BLOCK_REGEX, "")
      .replace(MATH_EVENT_HANDLER_TAG_REGEX, "")
      .replace(MATH_HTML_TAG_REGEX, "")
      .replace(MATH_UNCLOSED_DANGEROUS_TAG_REGEX, "")
      .replace(DANGEROUS_URI_SCHEME_REGEX, "");

    if (next === current) break;
    current = next;
  }

  return current.trim();
}

export function isSafeFigureUrl(raw: string): boolean {
  const value = raw.trim();
  if (!value) return false;

  // Caminhos locais controlados para figuras SVG/PNG otimizadas em client/public/figures/
  if (value.startsWith("/figures/")) {
    if (value.includes("..") || value.includes("\\") || value.includes(" ")) {
      return false;
    }
    return /^\/figures\/[a-zA-Z0-9._/-]+\.(svg|png|jpg|jpeg|webp)$/i.test(value);
  }

  try {
    const parsed = new URL(value);
    return parsed.protocol === "https:";
  } catch {
    return false;
  }
}

export function parseDurationToMs(duration: string): number {
  const trimmed = duration.trim();
  const match = /^(\d+)([smhd])?$/i.exec(trimmed);
  if (!match) {
    return 7 * 24 * 60 * 60 * 1000;
  }

  const amount = Number(match[1]);
  const unit = (match[2] || "s").toLowerCase();

  switch (unit) {
    case "s":
      return amount * 1000;
    case "m":
      return amount * 60 * 1000;
    case "h":
      return amount * 60 * 60 * 1000;
    case "d":
      return amount * 24 * 60 * 60 * 1000;
    default:
      return 7 * 24 * 60 * 60 * 1000;
  }
}

interface TurnstileVerifyResponse {
  success: boolean;
  "error-codes"?: string[];
}

export async function verifyTurnstileToken(
  token: string | undefined,
  remoteIp?: string
): Promise<{ ok: true; bypassed: boolean } | { ok: false; error: string }> {
  const secretKey = env.turnstileSecretKey;
  if (!secretKey) {
    // Em produção, falha fechado se TURNSTILE_SECRET_KEY não estiver configurado.
    if (env.nodeEnv === "production" || process.env.NODE_ENV === "production") {
      return {
        ok: false,
        error: "Verificação anti-robô indisponível no servidor. Tente novamente mais tarde.",
      };
    }
    return { ok: true, bypassed: true };
  }

  const cleaned = typeof token === "string" ? token.trim() : "";
  if (!cleaned) {
    return {
      ok: false,
      error: "Conclua a verificação anti-robô antes de continuar.",
    };
  }

  const body = new URLSearchParams();
  body.set("secret", secretKey);
  body.set("response", cleaned);
  if (remoteIp) {
    body.set("remoteip", remoteIp);
  }

  const controller = new AbortController();
  const timeout = setTimeout(() => controller.abort(), 5000);

  try {
    const response = await fetch(
      "https://challenges.cloudflare.com/turnstile/v0/siteverify",
      {
        method: "POST",
        headers: { "Content-Type": "application/x-www-form-urlencoded" },
        body,
        signal: controller.signal,
      }
    );

    if (!response.ok) {
      return {
        ok: false,
        error: "Não foi possível validar a verificação anti-robô. Tente novamente.",
      };
    }

    const data = (await response.json()) as TurnstileVerifyResponse;
    if (!data.success) {
      return {
        ok: false,
        error: "Verificação anti-robô inválida ou expirada. Tente novamente.",
      };
    }

    return { ok: true, bypassed: false };
  } catch {
    return {
      ok: false,
      error: "Falha ao validar a verificação anti-robô. Tente novamente.",
    };
  } finally {
    clearTimeout(timeout);
  }
}
