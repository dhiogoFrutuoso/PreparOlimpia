import bcrypt from "bcryptjs";
import { Router } from "express";
import jwt, { type SignOptions } from "jsonwebtoken";
import { z } from "zod";
import { env } from "../config/env.js";
import {
  requireAuth,
  requireDatabase,
  type AuthenticatedRequest,
} from "../middleware/auth.js";
import { User } from "../models/User.js";

export const authRouter = Router();

const registerSchema = z.object({
  name: z.string().trim().min(2, "Nome muito curto.").max(100),
  email: z.string().trim().email("E-mail inválido.").toLowerCase(),
  password: z.string().min(6, "A senha deve ter pelo menos 6 caracteres.").max(128),
});

const loginSchema = z.object({
  email: z.string().trim().email("E-mail inválido.").toLowerCase(),
  password: z.string().min(1, "Informe a senha."),
});

function signToken(payload: { sub: string; email: string; role: "student" | "admin" }): string {
  const options: SignOptions = {
    expiresIn: env.jwtExpiresIn as SignOptions["expiresIn"],
  };
  return jwt.sign(payload, env.jwtSecret, options);
}

authRouter.post("/register", requireDatabase, async (req, res) => {
  if (!env.jwtSecret) {
    res.status(503).json({
      error: "Autenticação indisponível: configure JWT_SECRET no servidor.",
    });
    return;
  }

  const parsed = registerSchema.safeParse(req.body);
  if (!parsed.success) {
    res.status(400).json({
      error: parsed.error.issues[0]?.message || "Dados inválidos.",
    });
    return;
  }

  const { name, email, password } = parsed.data;
  const existing = await User.findOne({ email }).lean();
  if (existing) {
    res.status(409).json({ error: "Este e-mail já está cadastrado." });
    return;
  }

  const passwordHash = await bcrypt.hash(password, 12);
  const user = await User.create({
    name,
    email,
    passwordHash,
    role: "student",
  });

  const token = signToken({
    sub: user._id.toString(),
    email: user.email,
    role: user.role,
  });

  res.status(201).json({
    token,
    user: {
      id: user._id.toString(),
      name: user.name,
      email: user.email,
      role: user.role,
      completedChecklistKeys: user.completedChecklistKeys,
    },
  });
});

authRouter.post("/login", requireDatabase, async (req, res) => {
  if (!env.jwtSecret) {
    res.status(503).json({
      error: "Autenticação indisponível: configure JWT_SECRET no servidor.",
    });
    return;
  }

  const parsed = loginSchema.safeParse(req.body);
  if (!parsed.success) {
    res.status(400).json({
      error: parsed.error.issues[0]?.message || "Credenciais inválidas.",
    });
    return;
  }

  const { email, password } = parsed.data;
  const user = await User.findOne({ email }).select("+passwordHash");
  if (!user) {
    res.status(401).json({ error: "E-mail ou senha incorretos." });
    return;
  }

  const valid = await bcrypt.compare(password, user.passwordHash);
  if (!valid) {
    res.status(401).json({ error: "E-mail ou senha incorretos." });
    return;
  }

  const token = signToken({
    sub: user._id.toString(),
    email: user.email,
    role: user.role,
  });

  res.json({
    token,
    user: {
      id: user._id.toString(),
      name: user.name,
      email: user.email,
      role: user.role,
      completedChecklistKeys: user.completedChecklistKeys,
    },
  });
});

authRouter.get("/me", requireDatabase, requireAuth, async (req: AuthenticatedRequest, res) => {
  const user = await User.findById(req.user!.sub).lean();
  if (!user) {
    res.status(404).json({ error: "Usuário não encontrado." });
    return;
  }

  res.json({
    user: {
      id: user._id.toString(),
      name: user.name,
      email: user.email,
      role: user.role,
      completedChecklistKeys: user.completedChecklistKeys,
    },
  });
});

const checklistSchema = z.object({
  keys: z.array(z.string().trim().min(1).max(60)).max(200),
});

authRouter.put(
  "/me/checklist",
  requireDatabase,
  requireAuth,
  async (req: AuthenticatedRequest, res) => {
    const parsed = checklistSchema.safeParse(req.body);
    if (!parsed.success) {
      res.status(400).json({ error: "Lista de progresso inválida." });
      return;
    }

    const uniqueKeys = Array.from(new Set(parsed.data.keys));
    const updated = await User.findByIdAndUpdate(
      req.user!.sub,
      { completedChecklistKeys: uniqueKeys },
      { new: true }
    ).lean();

    if (!updated) {
      res.status(404).json({ error: "Usuário não encontrado." });
      return;
    }

    res.json({ completedChecklistKeys: updated.completedChecklistKeys });
  }
);
