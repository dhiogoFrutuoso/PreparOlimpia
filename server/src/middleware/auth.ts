import type { NextFunction, Request, Response } from "express";
import jwt from "jsonwebtoken";
import { connectDatabase, isDatabaseConnected } from "../config/db.js";
import { env } from "../config/env.js";

export interface AuthPayload {
  sub: string;
  email: string;
  role: "student" | "admin";
}

export interface AuthenticatedRequest extends Request {
  user?: AuthPayload;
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
      error: "Banco de dados MongoDB não conectado. Configure MONGODB_URI no servidor.",
    });
    return;
  }
  next();
}

export function requireAuth(
  req: AuthenticatedRequest,
  res: Response,
  next: NextFunction
): void {
  if (!env.jwtSecret) {
    res.status(503).json({
      error: "Autenticação indisponível: configure JWT_SECRET no servidor.",
    });
    return;
  }

  const header = req.headers.authorization;
  if (!header || !header.startsWith("Bearer ")) {
    res.status(401).json({ error: "Token de autenticação ausente." });
    return;
  }

  const token = header.slice(7).trim();
  try {
    const decoded = jwt.verify(token, env.jwtSecret) as AuthPayload;
    req.user = decoded;
    next();
  } catch {
    res.status(401).json({ error: "Token inválido ou expirado." });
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
