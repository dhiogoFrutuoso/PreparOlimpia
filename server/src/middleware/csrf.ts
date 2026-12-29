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

function getExpectedProtocol(req: Request): "http:" | "https:" {
  const forwardedProto = req.headers["x-forwarded-proto"];
  if (typeof forwardedProto === "string" && forwardedProto.trim()) {
    const first = forwardedProto.split(",")[0].trim().toLowerCase();
    if (first === "https") return "https:";
    if (first === "http") return "http:";
  }

  if (req.protocol === "https") return "https:";
  if (req.protocol === "http") return "http:";
  return req.secure ? "https:" : "http:";
}

function isSameHostOrigin(origin: string, req: Request): boolean {
  const host = req.headers["x-forwarded-host"] || req.headers.host;
  if (!host || typeof host !== "string") return false;
  try {
    const parsed = new URL(origin);
    if (parsed.protocol !== "http:" && parsed.protocol !== "https:") {
      return false;
    }
    const expectedHost = host.split(",")[0].trim().toLowerCase();
    const expectedProtocol = getExpectedProtocol(req);
    return (
      parsed.protocol === expectedProtocol &&
      parsed.host.toLowerCase() === expectedHost
    );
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
