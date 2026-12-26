import type { NextFunction, Request, Response } from "express";
import { env } from "../config/env.js";
import { isAllowedOrigin, normalizeOrigin } from "../lib/security.js";

const SAFE_METHODS = new Set(["GET", "HEAD", "OPTIONS"]);

function extractOrigin(raw: string | undefined): string | null {
  if (!raw) return null;
  try {
    return normalizeOrigin(new URL(raw).origin);
  } catch {
    return null;
  }
}

function isSameHostOrigin(origin: string, req: Request): boolean {
  const host = req.headers["x-forwarded-host"] || req.headers.host;
  if (!host || typeof host !== "string") return false;
  try {
    const parsed = new URL(origin);
    return parsed.host === host.split(",")[0].trim();
  } catch {
    return false;
  }
}

export function requireSameOriginCsrf(
  req: Request,
  res: Response,
  next: NextFunction
): void {
  if (SAFE_METHODS.has(req.method.toUpperCase())) {
    next();
    return;
  }

  const originHeader =
    typeof req.headers.origin === "string"
      ? normalizeOrigin(req.headers.origin)
      : null;
  const refererOrigin =
    typeof req.headers.referer === "string"
      ? extractOrigin(req.headers.referer)
      : null;
  const requestOrigin = originHeader || refererOrigin;

  if (requestOrigin) {
    if (isAllowedOrigin(requestOrigin) || isSameHostOrigin(requestOrigin, req)) {
      next();
      return;
    }

    res.status(403).json({
      error: "Origem da requisição não permitida.",
    });
    return;
  }

  // Se houver cookie de sessão em uma escrita sem Origin nem Referer, bloqueia por segurança contra CSRF.
  const hasSessionCookie = Boolean(req.cookies?.[env.authCookieName]);
  if (hasSessionCookie && !req.headers.authorization) {
    res.status(403).json({
      error: "Cabeçalho de origem ausente para requisição autenticada.",
    });
    return;
  }

  next();
}
