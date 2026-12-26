import type { CookieOptions, NextFunction, Request, Response } from "express";
import jwt from "jsonwebtoken";
import { connectDatabase, isDatabaseConnected } from "../config/db.js";
import { env } from "../config/env.js";
import { parseDurationToMs } from "../lib/security.js";
import { User } from "../models/User.js";

export interface AuthPayload {
  sub: string;
  email: string;
  role: "student" | "admin";
  tv: number;
}

export interface AuthenticatedRequest extends Request {
  user?: AuthPayload;
}

function getBaseCookieOptions(): CookieOptions {
  return {
    httpOnly: true,
    secure: env.isProduction,
    sameSite: "lax",
    path: "/",
  };
}

export function setAuthCookie(res: Response, token: string): void {
  res.cookie(env.authCookieName, token, {
    ...getBaseCookieOptions(),
    maxAge: parseDurationToMs(env.jwtExpiresIn),
  });
}

export function clearAuthCookie(res: Response): void {
  res.clearCookie(env.authCookieName, getBaseCookieOptions());
}

export function extractAuthToken(req: Request): string | null {
  const cookieToken = req.cookies?.[env.authCookieName];
  if (typeof cookieToken === "string" && cookieToken.trim()) {
    return cookieToken.trim();
  }

  const header = req.headers.authorization;
  if (header && header.startsWith("Bearer ")) {
    const bearer = header.slice(7).trim();
    return bearer || null;
  }

  return null;
}

function isValidAuthPayload(decoded: unknown): decoded is AuthPayload {
  if (!decoded || typeof decoded !== "object") return false;
  const candidate = decoded as Record<string, unknown>;
  return (
    typeof candidate.sub === "string" &&
    candidate.sub.length > 0 &&
    typeof candidate.email === "string" &&
    candidate.email.length > 0 &&
    (candidate.role === "student" || candidate.role === "admin") &&
    typeof candidate.tv === "number" &&
    Number.isInteger(candidate.tv) &&
    candidate.tv >= 0
  );
}

export function verifyAuthToken(token: string): AuthPayload | null {
  if (!env.jwtSecret) return null;
  try {
    const decoded = jwt.verify(token, env.jwtSecret, {
      algorithms: ["HS256"],
    });
    return isValidAuthPayload(decoded) ? decoded : null;
  } catch {
    return null;
  }
}

export async function requireDatabase(
  _req: Request,
  res: Response,
  next: NextFunction
): Promise<void> {
  if (!isDatabaseConnected()) {
    await connectDatabase();
  }

  if (!isDatabaseConnected()) {
    res.status(503).json({
      error: "Banco de dados temporariamente indisponível. Tente novamente mais tarde.",
    });
    return;
  }
  next();
}

export async function requireAuth(
  req: AuthenticatedRequest,
  res: Response,
  next: NextFunction
): Promise<void> {
  if (!env.jwtSecret) {
    res.status(503).json({
      error: "Autenticação indisponível no momento.",
    });
    return;
  }

  const token = extractAuthToken(req);
  if (!token) {
    res.status(401).json({ error: "Sessão ausente. Faça login para continuar." });
    return;
  }

  const decoded = verifyAuthToken(token);
  if (!decoded) {
    clearAuthCookie(res);
    res.status(401).json({ error: "Sessão inválida ou expirada." });
    return;
  }

  try {
    const user = await User.findById(decoded.sub)
      .select("email role tokenVersion")
      .lean();

    if (!user || (user.tokenVersion ?? 0) !== decoded.tv) {
      clearAuthCookie(res);
      res.status(401).json({ error: "Sessão inválida ou expirada." });
      return;
    }

    req.user = {
      sub: decoded.sub,
      email: user.email,
      role: user.role,
      tv: user.tokenVersion ?? 0,
    };
    next();
  } catch {
    res.status(500).json({ error: "Não foi possível validar sua sessão." });
  }
}

export function requireRole(...roles: Array<"student" | "admin">) {
  return (req: AuthenticatedRequest, res: Response, next: NextFunction): void => {
    if (!req.user) {
      res.status(401).json({ error: "Não autenticado." });
      return;
    }
    if (!roles.includes(req.user.role)) {
      res.status(403).json({ error: "Permissão insuficiente para esta ação." });
      return;
    }
    next();
  };
}
