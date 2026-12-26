import bcrypt from "bcryptjs";
import { Router } from "express";
import jwt, { type SignOptions } from "jsonwebtoken";
import { z } from "zod";
import { env } from "../config/env.js";
import { sanitizeText, verifyTurnstileToken } from "../lib/security.js";
import {
  clearAuthCookie,
  requireAuth,
  requireDatabase,
  setAuthCookie,
  type AuthenticatedRequest,
} from "../middleware/auth.js";
import { apiWriteLimiter, authGeneralLimiter, authStrictLimiter } from "../middleware/rateLimit.js";
import { User } from "../models/User.js";

export const authRouter = Router();

authRouter.use(authGeneralLimiter);

const DUMMY_PASSWORD_HASH =
  "$2b$12$C6UzMDM.H6dfI/f/IKcEeO9aI3I4f6qQ1u0Z0X1Y2Z3a4b5c6d7e8";

const strongPasswordSchema = z
  .string()
  .min(8, "A senha deve ter pelo menos 8 caracteres.")
  .max(128, "A senha deve ter no máximo 128 caracteres.")
  .regex(/[a-z]/, "A senha deve incluir pelo menos uma letra minúscula.")
  .regex(/[A-Z]/, "A senha deve incluir pelo menos uma letra maiúscula.")
  .regex(/[0-9]/, "A senha deve incluir pelo menos um número.");

const registerSchema = z.object({
  name: z
    .string()
    .trim()
    .min(2, "Nome muito curto.")
    .max(100, "Nome muito longo."),
  email: z.string().trim().email("E-mail inválido.").max(160).toLowerCase(),
  password: strongPasswordSchema,
  turnstileToken: z.string().max(4096).optional(),
});

const loginSchema = z.object({
  email: z.string().trim().email("E-mail inválido.").max(160).toLowerCase(),
  password: z.string().min(1, "Informe a senha.").max(128),
  turnstileToken: z.string().max(4096).optional(),
});

function signToken(payload: {
  sub: string;
  email: string;
  role: "student" | "admin";
}): string {
  const options: SignOptions = {
    algorithm: "HS256",
    expiresIn: env.jwtExpiresIn as SignOptions["expiresIn"],
  };
  return jwt.sign(payload, env.jwtSecret, options);
}

interface SerializableProgressEntry {
  questionId: string;
  selectedOption?: string | null;
  correct: boolean;
  selfAssessed?: boolean | null;
  answeredAt?: Date | string | null;
}

function serializeProgressEntry(entry: SerializableProgressEntry) {
  return {
    questionId: entry.questionId,
    ...(entry.selectedOption ? { selectedOption: entry.selectedOption } : {}),
    correct: Boolean(entry.correct),
    selfAssessed: Boolean(entry.selfAssessed),
    answeredAt:
      entry.answeredAt instanceof Date
        ? entry.answeredAt.toISOString()
        : typeof entry.answeredAt === "string" && !Number.isNaN(Date.parse(entry.answeredAt))
          ? new Date(entry.answeredAt).toISOString()
          : new Date().toISOString(),
  };
}

function serializeUser(user: {
  _id: { toString(): string };
  name: string;
  email: string;
  role: "student" | "admin";
  completedChecklistKeys: string[];
  questionProgress?: SerializableProgressEntry[];
}) {
  return {
    id: user._id.toString(),
    name: user.name,
    email: user.email,
    role: user.role,
    completedChecklistKeys: user.completedChecklistKeys,
    questionProgress: (user.questionProgress || []).map(serializeProgressEntry),
  };
}

authRouter.post(
  "/register",
  authStrictLimiter,
  requireDatabase,
  async (req, res) => {
    if (!env.jwtSecret) {
      res.status(503).json({
        error: "Autenticação indisponível no momento.",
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

    const turnstile = await verifyTurnstileToken(parsed.data.turnstileToken, req.ip);
    if (!turnstile.ok) {
      res.status(400).json({ error: turnstile.error });
      return;
    }

    const cleanName = sanitizeText(parsed.data.name);
    if (cleanName.length < 2) {
      res.status(400).json({ error: "Informe um nome válido." });
      return;
    }

    const { email, password } = parsed.data;
    const existing = await User.findOne({ email }).lean();
    if (existing) {
      res.status(409).json({
        error: "Não foi possível concluir o cadastro com este e-mail.",
      });
      return;
    }

    const passwordHash = await bcrypt.hash(password, 12);
    const user = await User.create({
      name: cleanName,
      email,
      passwordHash,
      role: "student",
    });

    const token = signToken({
      sub: user._id.toString(),
      email: user.email,
      role: user.role,
    });
    setAuthCookie(res, token);

    res.status(201).json({
      user: serializeUser(user),
    });
  }
);

authRouter.post(
  "/login",
  authStrictLimiter,
  requireDatabase,
  async (req, res) => {
    if (!env.jwtSecret) {
      res.status(503).json({
        error: "Autenticação indisponível no momento.",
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

    const turnstile = await verifyTurnstileToken(parsed.data.turnstileToken, req.ip);
    if (!turnstile.ok) {
      res.status(400).json({ error: turnstile.error });
      return;
    }

    const { email, password } = parsed.data;
    const user = await User.findOne({ email }).select("+passwordHash");
    const hashToCompare = user?.passwordHash || DUMMY_PASSWORD_HASH;
    const valid = await bcrypt.compare(password, hashToCompare);

    if (!user || !valid) {
      res.status(401).json({ error: "E-mail ou senha incorretos." });
      return;
    }

    const token = signToken({
      sub: user._id.toString(),
      email: user.email,
      role: user.role,
    });
    setAuthCookie(res, token);

    res.json({
      user: serializeUser(user),
    });
  }
);

authRouter.post("/logout", (_req, res) => {
  clearAuthCookie(res);
  res.json({ ok: true });
});

authRouter.get(
  "/me",
  requireDatabase,
  requireAuth,
  async (req: AuthenticatedRequest, res) => {
    const user = await User.findById(req.user!.sub).lean();
    if (!user) {
      clearAuthCookie(res);
      res.status(401).json({ error: "Sessão inválida ou expirada." });
      return;
    }

    res.json({
      user: serializeUser(user),
    });
  }
);

const checklistSchema = z.object({
  keys: z
    .array(
      z
        .string()
        .trim()
        .min(1)
        .max(60)
        .regex(/^[a-zA-Z0-9:_-]+$/, "Chave de progresso inválida.")
    )
    .max(200),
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

const MAX_PROGRESS_ENTRIES = 500;

const questionProgressEntrySchema = z.object({
  questionId: z
    .string()
    .trim()
    .min(1, "ID de questão obrigatório.")
    .max(64, "ID de questão muito longo.")
    .regex(/^[a-zA-Z0-9_-]+$/, "ID de questão inválido."),
  selectedOption: z
    .string()
    .trim()
    .min(1)
    .max(4)
    .regex(/^[a-zA-Z0-9]+$/, "Alternativa inválida.")
    .optional(),
  correct: z.boolean(),
  selfAssessed: z.boolean().optional().default(false),
  answeredAt: z
    .string()
    .max(40)
    .refine((value) => !Number.isNaN(Date.parse(value)), {
      message: "Data de resposta inválida.",
    })
    .optional(),
});

const questionProgressSchema = z.object({
  entries: z.array(questionProgressEntrySchema).max(MAX_PROGRESS_ENTRIES),
});

authRouter.put(
  "/me/progress",
  apiWriteLimiter,
  requireDatabase,
  requireAuth,
  async (req: AuthenticatedRequest, res) => {
    const parsed = questionProgressSchema.safeParse(req.body);
    if (!parsed.success) {
      res.status(400).json({
        error:
          parsed.error.issues[0]?.message ||
          "Histórico de progresso inválido.",
      });
      return;
    }

    const now = Date.now();
    const byQuestionId = new Map<
      string,
      {
        questionId: string;
        selectedOption?: string;
        correct: boolean;
        selfAssessed: boolean;
        answeredAt: Date;
      }
    >();

    for (const entry of parsed.data.entries) {
      const parsedTime = entry.answeredAt ? Date.parse(entry.answeredAt) : now;
      const clampedTime = Math.min(parsedTime, now);
      byQuestionId.set(entry.questionId, {
        questionId: entry.questionId,
        ...(entry.selectedOption ? { selectedOption: entry.selectedOption } : {}),
        correct: entry.correct,
        selfAssessed: Boolean(entry.selfAssessed),
        answeredAt: new Date(clampedTime),
      });
    }

    const normalized = Array.from(byQuestionId.values()).slice(-MAX_PROGRESS_ENTRIES);

    const updated = await User.findByIdAndUpdate(
      req.user!.sub,
      { questionProgress: normalized },
      { new: true }
    ).lean();

    if (!updated) {
      res.status(404).json({ error: "Usuário não encontrado." });
      return;
    }

    res.json({
      questionProgress: (updated.questionProgress || []).map(serializeProgressEntry),
    });
  }
);
