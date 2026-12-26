import crypto from "node:crypto";
import { env } from "../config/env.js";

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
  // Remove caracteres de controle e tags HTML simples para mitigar XSS básico.
  return value
    .replace(/[\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F]/g, "")
    .replace(/<[^>]*>/g, "")
    .trim();
}

export function sanitizeMathContent(value: string): string {
  // Preserva desigualdades matemáticas (ex.: $x < 5$ e $y > 2$), removendo
  // apenas caracteres de controle e tags HTML explícitas/perigosas.
  return value
    .replace(/[\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F]/g, "")
    .replace(
      /<\s*\/?\s*(script|style|iframe|object|embed|svg|math|link|meta|img|a|form|input|button|textarea|select|div|span|p|br|b|i|u|strong|em)\b[^>]*>/gi,
      ""
    )
    .trim();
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
  if (!env.turnstileSecretKey) {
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
  body.set("secret", env.turnstileSecretKey);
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
