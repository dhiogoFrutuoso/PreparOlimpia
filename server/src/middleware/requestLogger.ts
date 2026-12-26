import crypto from "node:crypto";
import type { NextFunction, Request, Response } from "express";
import { env } from "../config/env.js";

export interface StructuredLogEntry {
  timestamp: string;
  level: "info" | "warn" | "error";
  event: string;
  env: string;
  requestId?: string;
  method?: string;
  path?: string;
  status?: number;
  durationMs?: number;
  errorName?: string;
  message?: string;
}

const REQUEST_ID_PATTERN = /^[a-zA-Z0-9._-]{1,64}$/;

export function getSafeLogPath(rawUrl: string | undefined): string {
  const value = (rawUrl || "/").split("?")[0].split("#")[0];
  return value.startsWith("/") ? value : `/${value}`;
}

export function resolveRequestId(rawHeader: unknown): string {
  if (typeof rawHeader === "string") {
    const trimmed = rawHeader.trim();
    if (REQUEST_ID_PATTERN.test(trimmed)) {
      return trimmed;
    }
  }
  return crypto.randomUUID();
}

export function emitStructuredLog(entry: StructuredLogEntry): void {
  const line = JSON.stringify(entry);
  if (entry.level === "error") {
    console.error(line);
  } else {
    console.log(line);
  }
}

export function buildRequestLogEntry(params: {
  requestId: string;
  method: string;
  originalUrl: string;
  status: number;
  durationMs: number;
  timestamp?: string;
}): StructuredLogEntry {
  const level: StructuredLogEntry["level"] =
    params.status >= 500 ? "error" : params.status >= 400 ? "warn" : "info";

  return {
    timestamp: params.timestamp || new Date().toISOString(),
    level,
    event: "http_request",
    env: env.appEnv,
    requestId: params.requestId,
    method: params.method.toUpperCase(),
    // Registra apenas o caminho sem query string para evitar vazamento de tokens ou e-mails.
    path: getSafeLogPath(params.originalUrl),
    status: params.status,
    durationMs: Number(params.durationMs.toFixed(1)),
  };
}

export function requestLogger(req: Request, res: Response, next: NextFunction): void {
  const requestId = resolveRequestId(req.headers["x-request-id"]);
  res.setHeader("X-Request-Id", requestId);
  res.locals.requestId = requestId;

  const startedAt = process.hrtime.bigint();

  res.on("finish", () => {
    if (!env.logRequests) return;

    const elapsedMs = Number(process.hrtime.bigint() - startedAt) / 1_000_000;
    const entry = buildRequestLogEntry({
      requestId,
      method: req.method,
      originalUrl: req.originalUrl || req.url,
      status: res.statusCode,
      durationMs: elapsedMs,
    });
    emitStructuredLog(entry);
  });

  next();
}
