import bcrypt from "bcryptjs";
import { Router } from "express";
import jwt, { type SignOptions } from "jsonwebtoken";
import { z } from "zod";
import { connectDatabase, isDatabaseConnected } from "../config/db.js";
import { env } from "../config/env.js";
import { sendPasswordResetEmail, sendVerificationEmail } from "../lib/email.js";
import {
  generateOpaqueToken,
  hashOpaqueToken,
  sanitizeText,
  verifyTurnstileToken,
} from "../lib/security.js";
import {
  clearAuthCookie,
  extractAuthToken,
  requireAuth,
  requireDatabase,
  setAuthCookie,
  verifyAuthToken,
  type AuthenticatedRequest,
} from "../middleware/auth.js";
import {
  DEFAULT_STUDY_GOALS,
  MAX_COMPLETED_STEPS_PER_TRACK,
  MAX_TRACK_PROGRESS_ENTRIES,
  STUDY_TIMEZONE,
  normalizeStudyActivityDates,
  studyTracksSyncSchema,
} from "../lib/studyTrackSchemas.js";
import {
  MAX_VIDEO_PROGRESS_ENTRIES,
  videoProgressSchema,
} from "../lib/videoSchemas.js";
import { apiWriteLimiter, authGeneralLimiter, authStrictLimiter } from "../middleware/rateLimit.js";
import { SimuladoAttempt } from "../models/SimuladoAttempt.js";
import { User } from "../models/User.js";

export const authRouter = Router();

authRouter.use(authGeneralLimiter);

const DUMMY_PASSWORD_HASH =
  "$2b$12$C6UzMDM.H6dfI/f/IKcEeO9aI3I4f6qQ1u0Z0X1Y2Z3a4b5c6d7e8";

const LOCKOUT_THRESHOLD = 5;
const LOCKOUT_MINUTES_STEPS = [1, 2, 5, 10, 15];
const GENERIC_LOGIN_ERROR = "E-mail ou senha incorretos.";
const GENERIC_FORGOT_MESSAGE =
  "Se o e-mail estiver cadastrado, enviaremos instruções para redefinir a senha nos próximos minutos.";

function getLockoutDurationMs(failedAttempts: number): number {
  if (failedAttempts < LOCKOUT_THRESHOLD) return 0;
  const idx = Math.min(
    failedAttempts - LOCKOUT_THRESHOLD,
    LOCKOUT_MINUTES_STEPS.length - 1
  );
  return LOCKOUT_MINUTES_STEPS[idx] * 60 * 1000;
}

const strongPasswordSchema = z
  .string()
  .min(8, "A senha deve ter pelo menos 8 caracteres.")
  .max(128, "A senha deve ter no máximo 128 caracteres.")
  .regex(/[a-z]/, "A senha deve incluir pelo menos uma letra minúscula.")
  .regex(/[A-Z]/, "A senha deve incluir pelo menos uma letra maiúscula.")
  .regex(/[0-9]/, "A senha deve incluir pelo menos um número.");

const nicknameSchema = z
  .string()
  .trim()
  .max(40, "O apelido deve ter no máximo 40 caracteres.")
  .refine(
    (value) =>
      value.length === 0 ||
      (value.length >= 2 && /^[\p{L}\p{N}\s._-]+$/u.test(value)),
    {
      message:
        "Use entre 2 e 40 caracteres (letras, números, espaço, ponto, hífen ou underline).",
    }
  );

const registerSchema = z.object({
  name: z
    .string()
    .trim()
    .min(2, "Nome muito curto.")
    .max(100, "Nome muito longo."),
  nickname: nicknameSchema.optional(),
  email: z.string().trim().email("E-mail inválido.").max(160).toLowerCase(),
  password: strongPasswordSchema,
  turnstileToken: z.string().max(4096).optional(),
});

const loginSchema = z.object({
  email: z.string().trim().email("E-mail inválido.").max(160).toLowerCase(),
  password: z.string().min(1, "Informe a senha.").max(128),
  turnstileToken: z.string().max(4096).optional(),
});

const updateProfileSchema = z
  .object({
    name: z
      .string()
      .trim()
      .min(2, "Nome muito curto.")
      .max(100, "Nome muito longo.")
      .optional(),
    nickname: nicknameSchema.optional(),
  })
  .refine((data) => data.name !== undefined || data.nickname !== undefined, {
    message: "Informe ao menos um campo para atualizar.",
  });

const deleteAccountSchema = z.object({
  password: z.string().min(1, "Informe sua senha atual para confirmar.").max(128),
  confirmation: z.literal("EXCLUIR", {
    message: 'Digite "EXCLUIR" em letras maiúsculas para confirmar.',
  }),
});

const forgotPasswordSchema = z.object({
  email: z.string().trim().email("E-mail inválido.").max(160).toLowerCase(),
  turnstileToken: z.string().max(4096).optional(),
});

const resetPasswordSchema = z.object({
  token: z
    .string()
    .trim()
    .min(16, "Token de redefinição inválido.")
    .max(256, "Token de redefinição inválido."),
  password: strongPasswordSchema,
});

const verifyEmailSchema = z.object({
  token: z
    .string()
    .trim()
    .min(16, "Token de verificação inválido.")
    .max(256, "Token de verificação inválido."),
});

function signToken(payload: {
  sub: string;
  email: string;
  role: "student" | "admin";
  tv: number;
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

interface SerializableVideoProgressEntry {
  videoId: string;
  watched?: boolean | null;
  saved?: boolean | null;
  updatedAt?: Date | string | null;
}

function serializeVideoProgressEntry(entry: SerializableVideoProgressEntry) {
  return {
    videoId: entry.videoId,
    watched: Boolean(entry.watched),
    saved: Boolean(entry.saved),
    updatedAt:
      entry.updatedAt instanceof Date
        ? entry.updatedAt.toISOString()
        : typeof entry.updatedAt === "string" && !Number.isNaN(Date.parse(entry.updatedAt))
          ? new Date(entry.updatedAt).toISOString()
          : new Date().toISOString(),
  };
}

interface SerializableTrackProgressEntry {
  trackId: string;
  status: "active" | "paused" | "completed";
  completedStepIds?: string[];
  startedAt?: Date | string | null;
  updatedAt?: Date | string | null;
  lastActivityAt?: Date | string | null;
}

function serializeIsoDate(value?: Date | string | null): string {
  if (value instanceof Date) return value.toISOString();
  if (typeof value === "string" && !Number.isNaN(Date.parse(value))) {
    return new Date(value).toISOString();
  }
  return new Date().toISOString();
}

function serializeTrackProgressEntry(entry: SerializableTrackProgressEntry) {
  return {
    trackId: entry.trackId,
    status: entry.status,
    completedStepIds: Array.from(new Set(entry.completedStepIds || [])),
    startedAt: serializeIsoDate(entry.startedAt),
    updatedAt: serializeIsoDate(entry.updatedAt),
    lastActivityAt: entry.lastActivityAt
      ? serializeIsoDate(entry.lastActivityAt)
      : null,
  };
}

function serializeStudyGoals(goals?: {
  weeklyQuestionsTarget?: number | null;
  weeklyVideosTarget?: number | null;
  weeklyModulesTarget?: number | null;
  timezone?: string | null;
} | null) {
  return {
    weeklyQuestionsTarget:
      typeof goals?.weeklyQuestionsTarget === "number"
        ? goals.weeklyQuestionsTarget
        : DEFAULT_STUDY_GOALS.weeklyQuestionsTarget,
    weeklyVideosTarget:
      typeof goals?.weeklyVideosTarget === "number"
        ? goals.weeklyVideosTarget
        : DEFAULT_STUDY_GOALS.weeklyVideosTarget,
    weeklyModulesTarget:
      typeof goals?.weeklyModulesTarget === "number"
        ? goals.weeklyModulesTarget
        : DEFAULT_STUDY_GOALS.weeklyModulesTarget,
    timezone: goals?.timezone || STUDY_TIMEZONE,
  };
}

function serializeUser(user: {
  _id: { toString(): string };
  name: string;
  nickname?: string | null;
  email: string;
  role: "student" | "admin";
  emailVerified?: boolean | null;
  createdAt?: Date | string | null;
  completedChecklistKeys: string[];
  questionProgress?: SerializableProgressEntry[];
  videoProgress?: SerializableVideoProgressEntry[];
  trackProgress?: SerializableTrackProgressEntry[];
  studyGoals?: {
    weeklyQuestionsTarget?: number | null;
    weeklyVideosTarget?: number | null;
    weeklyModulesTarget?: number | null;
    timezone?: string | null;
  } | null;
  studyActivityDates?: string[];
}) {
  return {
    id: user._id.toString(),
    name: user.name,
    nickname: user.nickname || "",
    email: user.email,
    role: user.role,
    emailVerified: Boolean(user.emailVerified),
    createdAt:
      user.createdAt instanceof Date
        ? user.createdAt.toISOString()
        : typeof user.createdAt === "string" && !Number.isNaN(Date.parse(user.createdAt))
          ? new Date(user.createdAt).toISOString()
          : undefined,
    completedChecklistKeys: user.completedChecklistKeys,
    questionProgress: (user.questionProgress || []).map(serializeProgressEntry),
    videoProgress: (user.videoProgress || []).map(serializeVideoProgressEntry),
    trackProgress: (user.trackProgress || []).map(serializeTrackProgressEntry),
    studyGoals: serializeStudyGoals(user.studyGoals),
    studyActivityDates: normalizeStudyActivityDates(user.studyActivityDates || []),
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

    const cleanNickname = parsed.data.nickname
      ? sanitizeText(parsed.data.nickname)
      : "";

    const { email, password } = parsed.data;
    const existing = await User.findOne({ email }).lean();
    if (existing) {
      res.status(409).json({
        error: "Não foi possível concluir o cadastro com este e-mail.",
      });
      return;
    }

    const passwordHash = await bcrypt.hash(password, 12);
    const verifyToken = generateOpaqueToken(32);
    const verifyTokenHash = hashOpaqueToken(verifyToken);
    const verifyExpiresAt = new Date(
      Date.now() + env.emailVerifyExpiresHours * 60 * 60 * 1000
    );

    const user = await User.create({
      name: cleanName,
      nickname: cleanNickname,
      email,
      passwordHash,
      role: "student",
      tokenVersion: 0,
      emailVerified: false,
      emailVerifyTokenHash: verifyTokenHash,
      emailVerifyExpiresAt: verifyExpiresAt,
    });

    const emailResult = await sendVerificationEmail({
      to: user.email,
      name: user.name,
      token: verifyToken,
    }).catch(() => ({ sent: false, provider: "none" as const }));

    const token = signToken({
      sub: user._id.toString(),
      email: user.email,
      role: user.role,
      tv: user.tokenVersion ?? 0,
    });
    setAuthCookie(res, token);

    res.status(201).json({
      user: serializeUser(user),
      emailVerificationSent: emailResult.sent,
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
    const now = Date.now();
    const user = await User.findOne({ email }).select(
      "+passwordHash +failedLoginAttempts +lockUntil"
    );

    const isLocked = Boolean(user?.lockUntil && user.lockUntil.getTime() > now);
    const hashToCompare =
      user && !isLocked && user.passwordHash
        ? user.passwordHash
        : DUMMY_PASSWORD_HASH;
    const valid = await bcrypt.compare(password, hashToCompare);

    // Resposta genérica idêntica para usuário inexistente, conta bloqueada ou senha errada
    // (impede enumeração de contas mantendo mitigação de timing e lockout progressivo).
    if (!user || isLocked || !valid) {
      if (user && !isLocked) {
        const nextAttempts = (user.failedLoginAttempts ?? 0) + 1;
        const lockMs = getLockoutDurationMs(nextAttempts);
        user.failedLoginAttempts = nextAttempts;
        user.lockUntil = lockMs > 0 ? new Date(now + lockMs) : null;
        await user.save();
      }
      res.status(401).json({ error: GENERIC_LOGIN_ERROR });
      return;
    }

    if ((user.failedLoginAttempts ?? 0) > 0 || user.lockUntil) {
      user.failedLoginAttempts = 0;
      user.lockUntil = null;
      await user.save();
    }

    const token = signToken({
      sub: user._id.toString(),
      email: user.email,
      role: user.role,
      tv: user.tokenVersion ?? 0,
    });
    setAuthCookie(res, token);

    res.json({
      user: serializeUser(user),
    });
  }
);

authRouter.post("/logout", async (req, res) => {
  const token = extractAuthToken(req);
  if (token) {
    const decoded = verifyAuthToken(token);
    if (decoded) {
      try {
        if (!isDatabaseConnected()) {
          await connectDatabase();
        }
        if (isDatabaseConnected()) {
          // Revoga todas as sessões ativas do usuário incrementando tokenVersion.
          await User.findByIdAndUpdate(decoded.sub, {
            $inc: { tokenVersion: 1 },
          });
        }
      } catch {
        // Mantém limpeza do cookie mesmo se o banco estiver indisponível.
      }
    }
  }

  clearAuthCookie(res);
  res.json({ ok: true });
});

authRouter.post(
  "/forgot-password",
  authStrictLimiter,
  requireDatabase,
  async (req, res) => {
    const parsed = forgotPasswordSchema.safeParse(req.body);
    if (!parsed.success) {
      res.status(400).json({
        error: parsed.error.issues[0]?.message || "Informe um e-mail válido.",
      });
      return;
    }

    const turnstile = await verifyTurnstileToken(parsed.data.turnstileToken, req.ip);
    if (!turnstile.ok) {
      res.status(400).json({ error: turnstile.error });
      return;
    }

    const user = await User.findOne({ email: parsed.data.email });
    if (user) {
      const rawToken = generateOpaqueToken(32);
      const tokenHash = hashOpaqueToken(rawToken);
      const expiresAt = new Date(
        Date.now() + env.passwordResetExpiresMinutes * 60 * 1000
      );

      user.passwordResetTokenHash = tokenHash;
      user.passwordResetExpiresAt = expiresAt;
      await user.save();

      await sendPasswordResetEmail({
        to: user.email,
        name: user.name,
        token: rawToken,
      }).catch(() => undefined);
    }

    // Sempre retorna a mesma resposta genérica para evitar enumeração de e-mails.
    res.json({
      ok: true,
      message: GENERIC_FORGOT_MESSAGE,
    });
  }
);

authRouter.post(
  "/reset-password",
  authStrictLimiter,
  requireDatabase,
  async (req, res) => {
    const parsed = resetPasswordSchema.safeParse(req.body);
    if (!parsed.success) {
      res.status(400).json({
        error: parsed.error.issues[0]?.message || "Dados de redefinição inválidos.",
      });
      return;
    }

    const tokenHash = hashOpaqueToken(parsed.data.token);
    const now = new Date();
    const user = await User.findOne({
      passwordResetTokenHash: tokenHash,
      passwordResetExpiresAt: { $gt: now },
    }).select("+passwordResetTokenHash +passwordResetExpiresAt");

    if (!user) {
      res.status(400).json({
        error: "Link de redefinição inválido ou expirado. Solicite um novo.",
      });
      return;
    }

    const passwordHash = await bcrypt.hash(parsed.data.password, 12);
    await User.findByIdAndUpdate(user._id, {
      $set: {
        passwordHash,
        passwordResetTokenHash: null,
        passwordResetExpiresAt: null,
        failedLoginAttempts: 0,
        lockUntil: null,
        lastPasswordChangedAt: now,
      },
      $inc: { tokenVersion: 1 },
    });

    clearAuthCookie(res);
    res.json({
      ok: true,
      message: "Senha redefinida com sucesso. Faça login com a nova senha.",
    });
  }
);

authRouter.post(
  "/verify-email",
  authStrictLimiter,
  requireDatabase,
  async (req, res) => {
    const parsed = verifyEmailSchema.safeParse(req.body);
    if (!parsed.success) {
      res.status(400).json({
        error: parsed.error.issues[0]?.message || "Link de verificação inválido.",
      });
      return;
    }

    const tokenHash = hashOpaqueToken(parsed.data.token);
    const user = await User.findOne({
      emailVerifyTokenHash: tokenHash,
      emailVerifyExpiresAt: { $gt: new Date() },
    }).select("+emailVerifyTokenHash +emailVerifyExpiresAt");

    if (!user) {
      res.status(400).json({
        error: "Link de verificação inválido ou expirado.",
      });
      return;
    }

    user.emailVerified = true;
    user.emailVerifyTokenHash = null;
    user.emailVerifyExpiresAt = null;
    await user.save();

    res.json({
      ok: true,
      message: "E-mail verificado com sucesso.",
    });
  }
);

authRouter.post(
  "/resend-verification",
  authStrictLimiter,
  requireDatabase,
  requireAuth,
  async (req: AuthenticatedRequest, res) => {
    const user = await User.findById(req.user!.sub);
    if (!user) {
      clearAuthCookie(res);
      res.status(401).json({ error: "Sessão inválida ou expirada." });
      return;
    }

    if (user.emailVerified) {
      res.json({
        ok: true,
        alreadyVerified: true,
        message: "Seu e-mail já está verificado.",
      });
      return;
    }

    const verifyToken = generateOpaqueToken(32);
    user.emailVerifyTokenHash = hashOpaqueToken(verifyToken);
    user.emailVerifyExpiresAt = new Date(
      Date.now() + env.emailVerifyExpiresHours * 60 * 60 * 1000
    );
    await user.save();

    const emailResult = await sendVerificationEmail({
      to: user.email,
      name: user.name,
      token: verifyToken,
    }).catch(() => ({ sent: false, provider: "none" as const }));

    res.json({
      ok: true,
      sent: emailResult.sent,
      message: emailResult.sent
        ? "Enviamos um novo link de confirmação para o seu e-mail."
        : "O envio automático de e-mails ainda não está configurado neste ambiente. Seu acesso aos estudos continua liberado normalmente.",
    });
  }
);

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

authRouter.patch(
  "/me",
  apiWriteLimiter,
  requireDatabase,
  requireAuth,
  async (req: AuthenticatedRequest, res) => {
    const parsed = updateProfileSchema.safeParse(req.body);
    if (!parsed.success) {
      res.status(400).json({
        error: parsed.error.issues[0]?.message || "Dados inválidos.",
      });
      return;
    }

    const updates: { name?: string; nickname?: string } = {};

    if (parsed.data.name !== undefined) {
      const cleanName = sanitizeText(parsed.data.name);
      if (cleanName.length < 2) {
        res.status(400).json({ error: "Informe um nome válido (mínimo 2 caracteres)." });
        return;
      }
      updates.name = cleanName;
    }

    if (parsed.data.nickname !== undefined) {
      const cleanNickname = sanitizeText(parsed.data.nickname);
      if (cleanNickname.length > 0 && cleanNickname.length < 2) {
        res.status(400).json({
          error: "O apelido deve ter pelo menos 2 caracteres ou ficar vazio.",
        });
        return;
      }
      updates.nickname = cleanNickname;
    }

    const updated = await User.findByIdAndUpdate(
      req.user!.sub,
      { $set: updates },
      { new: true }
    ).lean();

    if (!updated) {
      clearAuthCookie(res);
      res.status(404).json({ error: "Usuário não encontrado." });
      return;
    }

    res.json({ user: serializeUser(updated) });
  }
);

interface SerializableSimuladoAttempt {
  _id?: { toString(): string } | string;
  title: string;
  olympiad: string;
  level?: string | null;
  difficulty?: string | null;
  questionIds?: string[];
  answers?: Array<{
    questionId: string;
    selectedOption?: string | null;
    correct: boolean;
    topic: string;
    difficulty: string;
  }>;
  totalQuestions: number;
  correctCount: number;
  accuracyPercent: number;
  timerEnabled?: boolean | null;
  timeLimitSeconds?: number | null;
  elapsedSeconds?: number | null;
  byTopic?: Array<{
    topic: string;
    total: number;
    correct: number;
    accuracyPercent: number;
  }>;
  byDifficulty?: Array<{
    difficulty: string;
    total: number;
    correct: number;
    accuracyPercent: number;
  }>;
  completedAt?: Date | string | null;
  createdAt?: Date | string | null;
}

function serializeSimuladoAttempt(attempt: SerializableSimuladoAttempt) {
  return {
    id: attempt._id ? attempt._id.toString() : undefined,
    title: attempt.title,
    olympiad: attempt.olympiad,
    level: attempt.level || "",
    difficulty: attempt.difficulty || "todas",
    questionIds: Array.isArray(attempt.questionIds) ? attempt.questionIds : [],
    answers: (attempt.answers || []).map((ans) => ({
      questionId: ans.questionId,
      selectedOption: ans.selectedOption || "",
      correct: Boolean(ans.correct),
      topic: ans.topic,
      difficulty: ans.difficulty,
    })),
    totalQuestions: attempt.totalQuestions,
    correctCount: attempt.correctCount,
    accuracyPercent: attempt.accuracyPercent,
    timerEnabled: Boolean(attempt.timerEnabled),
    timeLimitSeconds:
      typeof attempt.timeLimitSeconds === "number" ? attempt.timeLimitSeconds : null,
    elapsedSeconds: typeof attempt.elapsedSeconds === "number" ? attempt.elapsedSeconds : 0,
    byTopic: (attempt.byTopic || []).map((item) => ({
      topic: item.topic,
      total: item.total,
      correct: item.correct,
      accuracyPercent: item.accuracyPercent,
    })),
    byDifficulty: (attempt.byDifficulty || []).map((item) => ({
      difficulty: item.difficulty,
      total: item.total,
      correct: item.correct,
      accuracyPercent: item.accuracyPercent,
    })),
    completedAt: serializeIsoDate(attempt.completedAt),
    createdAt: attempt.createdAt ? serializeIsoDate(attempt.createdAt) : undefined,
  };
}

authRouter.get(
  "/me/export",
  requireDatabase,
  requireAuth,
  async (req: AuthenticatedRequest, res) => {
    const user = await User.findById(req.user!.sub).lean();
    if (!user) {
      clearAuthCookie(res);
      res.status(401).json({ error: "Sessão inválida ou expirada." });
      return;
    }

    const simuladoAttemptsRaw = await SimuladoAttempt.find({ userId: user._id })
      .sort({ completedAt: -1 })
      .lean();
    const simuladoAttempts = (simuladoAttemptsRaw || []).map((attempt) =>
      serializeSimuladoAttempt(attempt as SerializableSimuladoAttempt)
    );

    const progress = (user.questionProgress || []).map(serializeProgressEntry);
    const totalAnswered = progress.length;
    const correctCount = progress.filter((item) => item.correct).length;
    const accuracyPercent =
      totalAnswered > 0 ? Math.round((correctCount / totalAnswered) * 100) : 0;

    const payload = {
      platform: "PreparOlímpia",
      schemaVersion: "1.1",
      exportedAt: new Date().toISOString(),
      account: {
        id: user._id.toString(),
        name: user.name,
        nickname: user.nickname || "",
        email: user.email,
        role: user.role,
        emailVerified: Boolean(user.emailVerified),
        createdAt:
          user.createdAt instanceof Date ? user.createdAt.toISOString() : undefined,
        updatedAt:
          user.updatedAt instanceof Date ? user.updatedAt.toISOString() : undefined,
      },
      summary: {
        totalAnswered,
        correctCount,
        accuracyPercent,
        checklistCompletedCount: (user.completedChecklistKeys || []).length,
        simuladoAttemptsCount: simuladoAttempts.length,
      },
      completedChecklistKeys: user.completedChecklistKeys || [],
      questionProgress: progress,
      videoProgress: (user.videoProgress || []).map(serializeVideoProgressEntry),
      trackProgress: (user.trackProgress || []).map(serializeTrackProgressEntry),
      simuladoAttempts,
      studyGoals: serializeStudyGoals(user.studyGoals),
      studyActivityDates: normalizeStudyActivityDates(user.studyActivityDates || []),
    };

    const dateStamp = new Date().toISOString().slice(0, 10);
    res.setHeader("Content-Type", "application/json; charset=utf-8");
    res.setHeader(
      "Content-Disposition",
      `attachment; filename="preparolimpia-dados-${dateStamp}.json"`
    );
    res.setHeader("Cache-Control", "no-store");
    res.send(JSON.stringify(payload, null, 2));
  }
);

authRouter.delete(
  "/me",
  authStrictLimiter,
  requireDatabase,
  requireAuth,
  async (req: AuthenticatedRequest, res) => {
    const parsed = deleteAccountSchema.safeParse(req.body);
    if (!parsed.success) {
      res.status(400).json({
        error: parsed.error.issues[0]?.message || "Confirmação inválida.",
      });
      return;
    }

    const user = await User.findById(req.user!.sub).select("+passwordHash");
    if (!user) {
      clearAuthCookie(res);
      res.status(404).json({ error: "Usuário não encontrado." });
      return;
    }

    const valid = await bcrypt.compare(parsed.data.password, user.passwordHash);
    if (!valid) {
      res.status(401).json({ error: "Senha atual incorreta." });
      return;
    }

    await User.findByIdAndUpdate(user._id, { $inc: { tokenVersion: 1 } });
    await SimuladoAttempt.deleteMany({ userId: user._id });
    await User.deleteOne({ _id: user._id });

    clearAuthCookie(res);
    res.json({
      ok: true,
      message: "Sua conta e os dados pessoais associados foram excluídos permanentemente.",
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
  apiWriteLimiter,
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

authRouter.put(
  "/me/videos",
  apiWriteLimiter,
  requireDatabase,
  requireAuth,
  async (req: AuthenticatedRequest, res) => {
    const parsed = videoProgressSchema.safeParse(req.body);
    if (!parsed.success) {
      res.status(400).json({
        error:
          parsed.error.issues[0]?.message ||
          "Histórico de videoaulas inválido.",
      });
      return;
    }

    const now = Date.now();
    const byVideoId = new Map<
      string,
      { videoId: string; watched: boolean; saved: boolean; updatedAt: Date }
    >();

    for (const entry of parsed.data.entries) {
      if (!entry.watched && !entry.saved) {
        byVideoId.delete(entry.videoId);
        continue;
      }
      const parsedTime = entry.updatedAt ? Date.parse(entry.updatedAt) : now;
      const clampedTime = Math.min(parsedTime, now);
      byVideoId.set(entry.videoId, {
        videoId: entry.videoId,
        watched: Boolean(entry.watched),
        saved: Boolean(entry.saved),
        updatedAt: new Date(clampedTime),
      });
    }

    const normalized = Array.from(byVideoId.values()).slice(
      -MAX_VIDEO_PROGRESS_ENTRIES
    );

    const updated = await User.findByIdAndUpdate(
      req.user!.sub,
      { videoProgress: normalized },
      { new: true }
    ).lean();

    if (!updated) {
      res.status(404).json({ error: "Usuário não encontrado." });
      return;
    }

    res.json({
      videoProgress: (updated.videoProgress || []).map(serializeVideoProgressEntry),
    });
  }
);

authRouter.put(
  "/me/tracks",
  apiWriteLimiter,
  requireDatabase,
  requireAuth,
  async (req: AuthenticatedRequest, res) => {
    const parsed = studyTracksSyncSchema.safeParse(req.body);
    if (!parsed.success) {
      res.status(400).json({
        error:
          parsed.error.issues[0]?.message ||
          "Dados de trilhas e metas inválidos.",
      });
      return;
    }

    const nowDate = new Date();
    const now = nowDate.getTime();
    const updateSet: Record<string, unknown> = {};

    if (parsed.data.tracks !== undefined) {
      const byTrackId = new Map<
        string,
        {
          trackId: string;
          status: "active" | "paused" | "completed";
          completedStepIds: string[];
          startedAt: Date;
          updatedAt: Date;
          lastActivityAt: Date | null;
        }
      >();

      for (const entry of parsed.data.tracks) {
        const startedTime = entry.startedAt
          ? Math.min(Date.parse(entry.startedAt), now)
          : now;
        const updatedTime = entry.updatedAt
          ? Math.min(Date.parse(entry.updatedAt), now)
          : now;
        const lastActivityTime = entry.lastActivityAt
          ? Math.min(Date.parse(entry.lastActivityAt), now)
          : null;

        byTrackId.set(entry.trackId, {
          trackId: entry.trackId,
          status: entry.status,
          completedStepIds: Array.from(new Set(entry.completedStepIds)).slice(
            -MAX_COMPLETED_STEPS_PER_TRACK
          ),
          startedAt: new Date(startedTime),
          updatedAt: new Date(updatedTime),
          lastActivityAt:
            lastActivityTime !== null ? new Date(lastActivityTime) : null,
        });
      }

      updateSet.trackProgress = Array.from(byTrackId.values()).slice(
        -MAX_TRACK_PROGRESS_ENTRIES
      );
    }

    if (parsed.data.goals !== undefined) {
      updateSet.studyGoals = {
        weeklyQuestionsTarget: parsed.data.goals.weeklyQuestionsTarget,
        weeklyVideosTarget: parsed.data.goals.weeklyVideosTarget,
        weeklyModulesTarget: parsed.data.goals.weeklyModulesTarget,
        timezone: STUDY_TIMEZONE,
      };
    }

    if (parsed.data.activityDates !== undefined) {
      updateSet.studyActivityDates = normalizeStudyActivityDates(
        parsed.data.activityDates,
        nowDate
      );
    }

    if (Object.keys(updateSet).length === 0) {
      res.status(400).json({ error: "Informe ao menos um campo para sincronizar." });
      return;
    }

    const updated = await User.findByIdAndUpdate(
      req.user!.sub,
      { $set: updateSet },
      { new: true }
    ).lean();

    if (!updated) {
      res.status(404).json({ error: "Usuário não encontrado." });
      return;
    }

    res.json({
      trackProgress: (updated.trackProgress || []).map(serializeTrackProgressEntry),
      studyGoals: serializeStudyGoals(updated.studyGoals),
      studyActivityDates: normalizeStudyActivityDates(
        updated.studyActivityDates || [],
        nowDate
      ),
    });
  }
);
