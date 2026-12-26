import { z } from "zod";
import {
  VIDEO_AREAS,
  VIDEO_DIFFICULTIES,
  VIDEO_DURATION_BUCKETS,
  VIDEO_FORMATS,
  VIDEO_OLYMPIADS,
  VIDEO_PLATFORMS,
} from "../models/VideoLesson.js";
import { sanitizeText } from "./security.js";

const httpsUrlSchema = z
  .string()
  .trim()
  .url("Informe uma URL válida.")
  .max(1000, "URL muito longa.")
  .refine((value) => value.startsWith("https://"), {
    message: "A URL externa deve usar HTTPS.",
  });

export const createVideoLessonSchema = z.object({
  title: z.string().trim().min(3, "Título muito curto.").max(160),
  description: z.string().trim().max(600).default(""),
  url: httpsUrlSchema,
  platform: z.enum(VIDEO_PLATFORMS),
  author: z.string().trim().min(2, "Informe o crédito do autor.").max(120),
  authorUrl: httpsUrlSchema.or(z.literal("")).default(""),
  area: z.enum(VIDEO_AREAS).default("matematica"),
  topic: z.string().trim().min(2, "Informe o conteúdo.").max(80),
  olympiads: z.array(z.enum(VIDEO_OLYMPIADS)).max(7).default([]),
  difficulty: z.enum(VIDEO_DIFFICULTIES).default("medio"),
  format: z.enum(VIDEO_FORMATS).default("aula"),
  durationMinutes: z
    .number()
    .int()
    .min(1, "A duração deve ser de pelo menos 1 minuto.")
    .max(3000, "Duração máxima excedida."),
  language: z.string().trim().min(2).max(20).default("pt-BR"),
  published: z.boolean().default(true),
});

export const videoListQuerySchema = z.object({
  topic: z.string().trim().max(80).optional(),
  area: z.enum(VIDEO_AREAS).optional(),
  olympiad: z.enum(VIDEO_OLYMPIADS).optional(),
  difficulty: z.enum(VIDEO_DIFFICULTIES).optional(),
  platform: z.enum(VIDEO_PLATFORMS).optional(),
  format: z.enum(VIDEO_FORMATS).optional(),
  duration: z.enum(VIDEO_DURATION_BUCKETS).optional(),
  page: z.number().int().min(1).max(1000).default(1),
  limit: z.number().int().min(1).max(60).default(24),
});

export const MAX_VIDEO_PROGRESS_ENTRIES = 500;

export const videoProgressEntrySchema = z.object({
  videoId: z
    .string()
    .trim()
    .min(1, "ID da videoaula obrigatório.")
    .max(64, "ID da videoaula muito longo.")
    .regex(/^[a-zA-Z0-9_-]+$/, "ID da videoaula inválido."),
  watched: z.boolean(),
  saved: z.boolean(),
  updatedAt: z
    .string()
    .max(40)
    .refine((value) => !Number.isNaN(Date.parse(value)), {
      message: "Data de atualização inválida.",
    })
    .optional(),
});

export const videoProgressSchema = z.object({
  entries: z.array(videoProgressEntrySchema).max(MAX_VIDEO_PROGRESS_ENTRIES),
});

export function getDurationFilterClause(
  bucket: (typeof VIDEO_DURATION_BUCKETS)[number]
): Record<string, number> {
  switch (bucket) {
    case "curta":
      return { $lte: 15 };
    case "media":
      return { $gt: 15, $lte: 45 };
    case "longa":
      return { $gt: 45 };
  }
}

export function sanitizeVideoLessonPayload(
  input: z.infer<typeof createVideoLessonSchema>
) {
  return {
    ...input,
    title: sanitizeText(input.title),
    description: sanitizeText(input.description),
    author: sanitizeText(input.author),
    topic: sanitizeText(input.topic),
    olympiads: Array.from(new Set(input.olympiads)),
  };
}
