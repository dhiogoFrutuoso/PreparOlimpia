import { Router } from "express";
import mongoose from "mongoose";
import { z } from "zod";
import {
  isCloudinaryConfigured,
  isValidImageDataUri,
  uploadQuestionFigure,
} from "../lib/cloudinary.js";
import {
  createQuestionSchema,
  QUESTION_OLYMPIAD_VALUES,
  sanitizeQuestionPayload,
  updateQuestionSchema,
} from "../lib/questionSchemas.js";
import { sanitizeText } from "../lib/security.js";
import {
  requireAuth,
  requireDatabase,
  requireRole,
  type AuthenticatedRequest,
} from "../middleware/auth.js";
import { apiWriteLimiter } from "../middleware/rateLimit.js";
import {
  CONTACT_STATUSES,
  CONTACT_SUBJECTS,
  ContactMessage,
} from "../models/ContactMessage.js";
import {
  ALL_EXAM_TOPICS,
  EXAM_AREAS,
  ExamQuestionTag,
  QUESTION_DIFFICULTIES,
} from "../models/ExamQuestionTag.js";
import { PAST_EXAM_OLYMPIADS, PastExam } from "../models/PastExam.js";
import { Question } from "../models/Question.js";

export const adminRouter = Router();

// RBAC estrito em TODO o painel administrativo
adminRouter.use(requireDatabase, requireAuth, requireRole("admin"));

const httpUrlSchema = z
  .string()
  .trim()
  .url("Informe uma URL válida.")
  .refine((value) => value.startsWith("https://") || value.startsWith("http://"), {
    message: "URL deve usar http:// ou https://.",
  });

const pastExamSchema = z.object({
  olympiad: z.enum(PAST_EXAM_OLYMPIADS),
  year: z.number().int().min(1979).max(2100),
  edition: z.string().trim().max(80).default(""),
  phase: z.string().trim().min(1).max(60),
  level: z.string().trim().min(1).max(60),
  variant: z.string().trim().max(60).default(""),
  examPdfUrl: httpUrlSchema,
  answerKeyUrl: httpUrlSchema.or(z.literal("")).default(""),
  solutionUrl: httpUrlSchema.or(z.literal("")).default(""),
  officialPortalUrl: httpUrlSchema,
  published: z.boolean().default(true),
});

const updatePastExamSchema = pastExamSchema.partial();

const examTagSchema = z.object({
  pastExamId: z.string().trim().optional().nullable(),
  area: z.enum(EXAM_AREAS).default("matematica"),
  olympiad: z.enum(PAST_EXAM_OLYMPIADS),
  year: z.number().int().min(1979).max(2100),
  phase: z.string().trim().min(1).max(60).default("1ª Fase"),
  level: z.string().trim().min(1).max(60),
  questionNumber: z.number().int().min(1).max(100),
  title: z.string().trim().min(3).max(160),
  summary: z.string().trim().max(400).default(""),
  topic: z.enum(ALL_EXAM_TOPICS),
  subtopics: z.array(z.string().trim().min(1).max(80)).max(16).default([]),
  difficulty: z.enum(QUESTION_DIFFICULTIES).default("medio"),
  examPdfUrl: httpUrlSchema,
  answerKeyUrl: httpUrlSchema.or(z.literal("")).default(""),
  solutionUrl: httpUrlSchema.or(z.literal("")).default(""),
  officialPortalUrl: httpUrlSchema.or(z.literal("")).default(""),
  published: z.boolean().default(true),
});

const updateExamTagSchema = examTagSchema.partial();

const updateContactSchema = z.object({
  status: z.enum(CONTACT_STATUSES).optional(),
  adminNote: z.string().trim().max(1000).optional(),
});

const uploadImageSchema = z.object({
  dataUri: z
    .string()
    .trim()
    .min(32, "Imagem inválida.")
    .max(2_900_000, "Imagem muito grande (limite de 2 MB).")
    .refine((value) => isValidImageDataUri(value), {
      message: "Formato não suportado ou arquivo inválido. Envie PNG, JPEG, WEBP ou GIF de até 2 MB.",
    }),
  name: z.string().trim().max(80).optional(),
});

function escapeRegex(value: string): string {
  return value.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
}

function parseIntParam(raw: unknown, fallback: number, min: number, max: number): number {
  if (typeof raw !== "string" || !/^\d+$/.test(raw.trim())) return fallback;
  const parsed = Number.parseInt(raw.trim(), 10);
  if (!Number.isFinite(parsed) || parsed < min || parsed > max) return fallback;
  return parsed;
}

const NOT_DELETED = { $or: [{ deletedAt: null }, { deletedAt: { $exists: false } }] };

// ---------- Visão Geral ----------
adminRouter.get("/overview", async (_req, res) => {
  const [
    publishedQuestions,
    draftQuestions,
    deletedQuestions,
    pastExams,
    examTags,
    newMessages,
    inReviewMessages,
    resolvedMessages,
  ] = await Promise.all([
    Question.countDocuments({ published: true, ...NOT_DELETED }),
    Question.countDocuments({ published: false, ...NOT_DELETED }),
    Question.countDocuments({ deletedAt: { $ne: null } }),
    PastExam.countDocuments({}),
    ExamQuestionTag.countDocuments({}),
    ContactMessage.countDocuments({ status: "new" }),
    ContactMessage.countDocuments({ status: "in_review" }),
    ContactMessage.countDocuments({ status: { $in: ["resolved", "reviewed"] } }),
  ]);

  res.json({
    questions: {
      published: publishedQuestions,
      draft: draftQuestions,
      deleted: deletedQuestions,
    },
    pastExams,
    examTags,
    contacts: {
      new: newMessages,
      inReview: inReviewMessages,
      resolved: resolvedMessages,
    },
    cloudinaryConfigured: isCloudinaryConfigured(),
  });
});

// ---------- Questões Autorais ----------
adminRouter.get("/questions", async (req, res) => {
  const status = typeof req.query.status === "string" ? req.query.status.trim() : "all";
  const filter: Record<string, unknown> = {};

  if (status === "published") {
    filter.published = true;
    Object.assign(filter, NOT_DELETED);
  } else if (status === "draft") {
    filter.published = false;
    Object.assign(filter, NOT_DELETED);
  } else if (status === "deleted") {
    filter.deletedAt = { $ne: null };
  }

  if (typeof req.query.olympiad === "string" && req.query.olympiad.trim()) {
    const olympiad = req.query.olympiad.trim().toLowerCase();
    if ((QUESTION_OLYMPIAD_VALUES as readonly string[]).includes(olympiad)) {
      filter.olympiad = olympiad;
    }
  }

  if (typeof req.query.topic === "string" && req.query.topic.trim()) {
    filter.topic = sanitizeText(req.query.topic).slice(0, 80);
  }

  if (typeof req.query.q === "string" && req.query.q.trim()) {
    const regex = new RegExp(escapeRegex(req.query.q.trim().slice(0, 80)), "i");
    filter.$and = [
      ...(Array.isArray(filter.$and) ? (filter.$and as Record<string, unknown>[]) : []),
      { $or: [{ title: regex }, { statement: regex }] },
    ];
  }

  const page = parseIntParam(req.query.page, 1, 1, 10000);
  const limit = parseIntParam(req.query.limit, 20, 1, 100);
  const skip = (page - 1) * limit;

  const [items, total] = await Promise.all([
    Question.find(filter).sort({ updatedAt: -1, createdAt: -1 }).skip(skip).limit(limit).lean(),
    Question.countDocuments(filter),
  ]);

  res.json({
    items,
    total,
    page,
    limit,
    totalPages: Math.max(1, Math.ceil(total / limit)),
  });
});

adminRouter.post("/questions/upload-image", apiWriteLimiter, async (req, res) => {
  if (!isCloudinaryConfigured()) {
    res.status(503).json({
      error:
        "Upload via Cloudinary não está configurado neste ambiente. Use uma URL HTTPS ou caminho local /figures/.",
    });
    return;
  }

  const parsed = uploadImageSchema.safeParse(req.body);
  if (!parsed.success) {
    res.status(400).json({
      error: parsed.error.issues[0]?.message || "Dados da imagem inválidos.",
    });
    return;
  }

  try {
    const uploaded = await uploadQuestionFigure(parsed.data.dataUri, parsed.data.name);
    res.status(201).json(uploaded);
  } catch (err) {
    console.error("[Cloudinary Upload Error]", err instanceof Error ? err.message : err);
    res.status(502).json({ error: "Não foi possível enviar a imagem para o Cloudinary." });
  }
});

adminRouter.post(
  "/questions",
  apiWriteLimiter,
  async (req: AuthenticatedRequest, res) => {
    const parsed = createQuestionSchema.safeParse(req.body);
    if (!parsed.success) {
      res.status(400).json({
        error: parsed.error.issues[0]?.message || "Dados da questão inválidos.",
      });
      return;
    }

    const sanitized = sanitizeQuestionPayload(parsed.data);
    const created = await Question.create({
      ...sanitized,
      deletedAt: null,
      createdBy: req.user!.sub,
    });

    res.status(201).json(created);
  }
);

adminRouter.patch("/questions/:id", apiWriteLimiter, async (req, res) => {
  const id = String(req.params.id);
  if (!mongoose.isValidObjectId(id)) {
    res.status(400).json({ error: "ID de questão inválido." });
    return;
  }

  const parsed = updateQuestionSchema.safeParse(req.body);
  if (!parsed.success) {
    res.status(400).json({
      error: parsed.error.issues[0]?.message || "Dados inválidos.",
    });
    return;
  }

  const { restore, ...rest } = parsed.data;
  const sanitized = sanitizeQuestionPayload(rest);
  if (restore) {
    sanitized.deletedAt = null;
  }

  const updated = await Question.findByIdAndUpdate(id, sanitized, { new: true }).lean();
  if (!updated) {
    res.status(404).json({ error: "Questão não encontrada." });
    return;
  }

  res.json(updated);
});

adminRouter.delete("/questions/:id", apiWriteLimiter, async (req, res) => {
  const id = String(req.params.id);
  if (!mongoose.isValidObjectId(id)) {
    res.status(400).json({ error: "ID de questão inválido." });
    return;
  }

  const archived = await Question.findByIdAndUpdate(
    id,
    { $set: { published: false, deletedAt: new Date() } },
    { new: true }
  ).lean();

  if (!archived) {
    res.status(404).json({ error: "Questão não encontrada." });
    return;
  }

  res.json({ ok: true, item: archived });
});

// ---------- PastExam ----------
adminRouter.get("/past-exams", async (req, res) => {
  const filter: Record<string, unknown> = {};
  if (typeof req.query.olympiad === "string" && req.query.olympiad.trim()) {
    const olympiad = req.query.olympiad.trim().toLowerCase();
    if ((PAST_EXAM_OLYMPIADS as readonly string[]).includes(olympiad)) {
      filter.olympiad = olympiad;
    }
  }
  if (typeof req.query.year === "string" && /^\d{4}$/.test(req.query.year.trim())) {
    filter.year = Number.parseInt(req.query.year.trim(), 10);
  }

  const limit = parseIntParam(req.query.limit, 100, 1, 250);
  const items = await PastExam.find(filter)
    .sort({ year: -1, olympiad: 1, phase: 1, level: 1, variant: 1 })
    .limit(limit)
    .lean();

  res.json({ items, total: items.length });
});

adminRouter.post("/past-exams", apiWriteLimiter, async (req, res) => {
  const parsed = pastExamSchema.safeParse(req.body);
  if (!parsed.success) {
    res.status(400).json({
      error: parsed.error.issues[0]?.message || "Dados da prova inválidos.",
    });
    return;
  }

  try {
    const created = await PastExam.create({
      ...parsed.data,
      edition: sanitizeText(parsed.data.edition),
      phase: sanitizeText(parsed.data.phase),
      level: sanitizeText(parsed.data.level),
      variant: sanitizeText(parsed.data.variant),
    });
    res.status(201).json(created);
  } catch (error) {
    const isDuplicate =
      error instanceof Error && "code" in error && (error as { code?: number }).code === 11000;
    res.status(isDuplicate ? 409 : 400).json({
      error: isDuplicate
        ? "Já existe uma prova com essa olimpíada, ano, fase, nível e variante."
        : "Não foi possível salvar a prova.",
    });
  }
});

adminRouter.patch("/past-exams/:id", apiWriteLimiter, async (req, res) => {
  const id = String(req.params.id);
  if (!mongoose.isValidObjectId(id)) {
    res.status(400).json({ error: "ID de prova inválido." });
    return;
  }

  const parsed = updatePastExamSchema.safeParse(req.body);
  if (!parsed.success) {
    res.status(400).json({
      error: parsed.error.issues[0]?.message || "Dados inválidos.",
    });
    return;
  }

  const payload: Record<string, unknown> = { ...parsed.data };
  for (const field of ["edition", "phase", "level", "variant"] as const) {
    if (typeof payload[field] === "string") {
      payload[field] = sanitizeText(payload[field] as string);
    }
  }

  try {
    const updated = await PastExam.findByIdAndUpdate(id, payload, { new: true }).lean();
    if (!updated) {
      res.status(404).json({ error: "Prova não encontrada." });
      return;
    }
    res.json(updated);
  } catch {
    res.status(409).json({
      error: "Conflito com outra prova existente (mesma olimpíada, ano, fase, nível e variante).",
    });
  }
});

adminRouter.delete("/past-exams/:id", apiWriteLimiter, async (req, res) => {
  const id = String(req.params.id);
  if (!mongoose.isValidObjectId(id)) {
    res.status(400).json({ error: "ID de prova inválido." });
    return;
  }

  const deleted = await PastExam.findByIdAndDelete(id).lean();
  if (!deleted) {
    res.status(404).json({ error: "Prova não encontrada." });
    return;
  }

  res.status(204).send();
});

// ---------- ExamQuestionTag ----------
adminRouter.get("/exam-questions", async (req, res) => {
  const filter: Record<string, unknown> = {};
  if (typeof req.query.olympiad === "string" && req.query.olympiad.trim()) {
    const olympiad = req.query.olympiad.trim().toLowerCase();
    if ((PAST_EXAM_OLYMPIADS as readonly string[]).includes(olympiad)) {
      filter.olympiad = olympiad;
    }
  }
  if (typeof req.query.topic === "string" && req.query.topic.trim()) {
    const topic = req.query.topic.trim();
    if ((ALL_EXAM_TOPICS as readonly string[]).includes(topic)) {
      filter.topic = topic;
    }
  }
  if (typeof req.query.area === "string" && req.query.area.trim()) {
    const area = req.query.area.trim().toLowerCase();
    if ((EXAM_AREAS as readonly string[]).includes(area)) {
      filter.area = area;
    }
  }
  if (typeof req.query.year === "string" && /^\d{4}$/.test(req.query.year.trim())) {
    filter.year = Number.parseInt(req.query.year.trim(), 10);
  }

  const limit = parseIntParam(req.query.limit, 100, 1, 250);
  const items = await ExamQuestionTag.find(filter)
    .sort({ year: -1, olympiad: 1, phase: 1, level: 1, questionNumber: 1 })
    .limit(limit)
    .lean();

  res.json({ items, total: items.length });
});

adminRouter.post("/exam-questions", apiWriteLimiter, async (req, res) => {
  const parsed = examTagSchema.safeParse(req.body);
  if (!parsed.success) {
    res.status(400).json({
      error: parsed.error.issues[0]?.message || "Dados da tag inválidos.",
    });
    return;
  }

  const { pastExamId, ...rest } = parsed.data;
  if (pastExamId && !mongoose.isValidObjectId(pastExamId)) {
    res.status(400).json({ error: "pastExamId inválido." });
    return;
  }

  try {
    const created = await ExamQuestionTag.create({
      ...rest,
      title: sanitizeText(rest.title),
      summary: sanitizeText(rest.summary),
      phase: sanitizeText(rest.phase),
      level: sanitizeText(rest.level),
      subtopics: rest.subtopics.map((s) => sanitizeText(s)).filter(Boolean),
      pastExamId: pastExamId || null,
    });
    res.status(201).json(created);
  } catch (error) {
    const isDuplicate =
      error instanceof Error && "code" in error && (error as { code?: number }).code === 11000;
    res.status(isDuplicate ? 409 : 400).json({
      error: isDuplicate
        ? "Essa questão já está mapeada (mesma olimpíada, ano, fase, nível e número)."
        : "Não foi possível salvar a questão mapeada.",
    });
  }
});

adminRouter.patch("/exam-questions/:id", apiWriteLimiter, async (req, res) => {
  const id = String(req.params.id);
  if (!mongoose.isValidObjectId(id)) {
    res.status(400).json({ error: "ID inválido." });
    return;
  }

  const parsed = updateExamTagSchema.safeParse(req.body);
  if (!parsed.success) {
    res.status(400).json({
      error: parsed.error.issues[0]?.message || "Dados inválidos.",
    });
    return;
  }

  const payload: Record<string, unknown> = { ...parsed.data };
  if ("pastExamId" in payload) {
    const pid = payload.pastExamId as string | null | undefined;
    if (pid && !mongoose.isValidObjectId(pid)) {
      res.status(400).json({ error: "pastExamId inválido." });
      return;
    }
    payload.pastExamId = pid || null;
  }
  for (const field of ["title", "summary", "phase", "level"] as const) {
    if (typeof payload[field] === "string") {
      payload[field] = sanitizeText(payload[field] as string);
    }
  }
  if (Array.isArray(payload.subtopics)) {
    payload.subtopics = (payload.subtopics as string[])
      .map((s) => sanitizeText(s))
      .filter(Boolean);
  }

  const updated = await ExamQuestionTag.findByIdAndUpdate(id, payload, { new: true }).lean();
  if (!updated) {
    res.status(404).json({ error: "Questão mapeada não encontrada." });
    return;
  }
  res.json(updated);
});

adminRouter.delete("/exam-questions/:id", apiWriteLimiter, async (req, res) => {
  const id = String(req.params.id);
  if (!mongoose.isValidObjectId(id)) {
    res.status(400).json({ error: "ID inválido." });
    return;
  }

  const deleted = await ExamQuestionTag.findByIdAndDelete(id).lean();
  if (!deleted) {
    res.status(404).json({ error: "Questão mapeada não encontrada." });
    return;
  }
  res.status(204).send();
});

// ---------- Mensagens de Contato / Reportes / LGPD / Takedown ----------
adminRouter.get("/contact", async (req, res) => {
  const filter: Record<string, unknown> = {};

  if (typeof req.query.status === "string" && req.query.status.trim()) {
    const st = req.query.status.trim();
    if (st === "resolved") {
      filter.status = { $in: ["resolved", "reviewed"] };
    } else if ((CONTACT_STATUSES as readonly string[]).includes(st)) {
      filter.status = st;
    }
  }

  if (typeof req.query.subject === "string" && req.query.subject.trim()) {
    const subject = req.query.subject.trim();
    if ((CONTACT_SUBJECTS as readonly string[]).includes(subject)) {
      filter.subject = subject;
    }
  }

  const limit = parseIntParam(req.query.limit, 100, 1, 250);
  const items = await ContactMessage.find(filter)
    .sort({ createdAt: -1 })
    .limit(limit)
    .lean();

  res.json({ items, total: items.length });
});

adminRouter.patch("/contact/:id", apiWriteLimiter, async (req, res) => {
  const id = String(req.params.id);
  if (!mongoose.isValidObjectId(id)) {
    res.status(400).json({ error: "ID de mensagem inválido." });
    return;
  }

  const parsed = updateContactSchema.safeParse(req.body);
  if (!parsed.success) {
    res.status(400).json({
      error: parsed.error.issues[0]?.message || "Dados inválidos.",
    });
    return;
  }

  const payload: Record<string, unknown> = {};
  if (parsed.data.status !== undefined) {
    payload.status = parsed.data.status;
  }
  if (parsed.data.adminNote !== undefined) {
    payload.adminNote = sanitizeText(parsed.data.adminNote);
  }

  const updated = await ContactMessage.findByIdAndUpdate(id, payload, { new: true }).lean();
  if (!updated) {
    res.status(404).json({ error: "Mensagem não encontrada." });
    return;
  }

  res.json(updated);
});
