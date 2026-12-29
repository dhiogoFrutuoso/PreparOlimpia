import { z } from "zod";
import { isSafeFigureUrl, sanitizeMathContent, sanitizeText } from "./security.js";

export const QUESTION_OLYMPIAD_VALUES = [
  "mandacaru",
  "canguru",
  "obmep",
  "obm",
  "cactus",
  "omif",
  "oba",
  "enem",
  "vestibulares",
  "concursos",
  "geral",
] as const;

export const QUESTION_DIFFICULTY_VALUES = ["facil", "medio", "dificil"] as const;

export const questionFigureSchema = z
  .object({
    url: z
      .string()
      .trim()
      .min(1, "Informe a URL da figura.")
      .max(1000, "URL da figura muito longa.")
      .refine((value) => isSafeFigureUrl(value), {
        message:
          "A figura deve usar HTTPS ou um caminho local seguro em /figures/ (SVG, PNG, JPG ou WEBP).",
      }),
    alt: z
      .string()
      .trim()
      .min(3, "Informe um texto alternativo (alt) descritivo com pelo menos 3 caracteres.")
      .max(240, "Texto alternativo muito longo (máximo 240 caracteres)."),
    caption: z.string().trim().max(240).optional().default(""),
  })
  .strict();

export const createQuestionSchema = z
  .object({
    title: z.string().trim().min(3, "Título muito curto.").max(140),
    statement: z.string().trim().min(10, "Enunciado muito curto.").max(10000),
    olympiad: z.enum(QUESTION_OLYMPIAD_VALUES),
    level: z.string().trim().min(1, "Informe o nível.").max(60),
    topic: z.string().trim().min(2, "Informe o tema.").max(80),
    subtopic: z.string().trim().max(80).optional().default(""),
    competency: z.string().trim().max(20).optional().default(""),
    difficulty: z.enum(QUESTION_DIFFICULTY_VALUES).default("medio"),
    type: z.enum(["multipla_escolha", "dissertativa"]).default("multipla_escolha"),
    options: z
      .array(
        z.object({
          label: z.string().trim().min(1).max(4),
          text: z.string().trim().min(1).max(1000),
        })
      )
      .max(10)
      .default([]),
    correctOption: z.string().trim().max(4).optional().nullable(),
    hint: z.string().trim().max(2000).default(""),
    authorSolution: z.string().trim().max(15000).default(""),
    figure: questionFigureSchema.nullable().optional(),
    isOriginal: z.boolean().default(true),
    sourceNote: z.string().trim().max(240).optional(),
    published: z.boolean().default(false),
  })
  .superRefine((data, ctx) => {
    if (data.type === "multipla_escolha") {
      if (data.options.length < 2) {
        ctx.addIssue({
          code: z.ZodIssueCode.custom,
          path: ["options"],
          message: "Questões de múltipla escolha precisam de pelo menos 2 alternativas.",
        });
      }
      if (data.correctOption) {
        const norm = data.correctOption.trim().toUpperCase();
        const exists = data.options.some((opt) => opt.label.trim().toUpperCase() === norm);
        if (!exists) {
          ctx.addIssue({
            code: z.ZodIssueCode.custom,
            path: ["correctOption"],
            message: "A alternativa correta deve corresponder a uma das opções cadastradas.",
          });
        }
      }
    }
  });

export const updateQuestionSchema = z.object({
  title: z.string().trim().min(3, "Título muito curto.").max(140).optional(),
  statement: z.string().trim().min(10, "Enunciado muito curto.").max(10000).optional(),
  olympiad: z.enum(QUESTION_OLYMPIAD_VALUES).optional(),
  level: z.string().trim().min(1, "Informe o nível.").max(60).optional(),
  topic: z.string().trim().min(2, "Informe o tema.").max(80).optional(),
  subtopic: z.string().trim().max(80).optional(),
  competency: z.string().trim().max(20).optional(),
  difficulty: z.enum(QUESTION_DIFFICULTY_VALUES).optional(),
  type: z.enum(["multipla_escolha", "dissertativa"]).optional(),
  options: z
    .array(
      z.object({
        label: z.string().trim().min(1).max(4),
        text: z.string().trim().min(1).max(1000),
      })
    )
    .max(10)
    .optional(),
  correctOption: z.string().trim().max(4).optional().nullable(),
  hint: z.string().trim().max(2000).optional(),
  authorSolution: z.string().trim().max(15000).optional(),
  figure: questionFigureSchema.nullable().optional(),
  isOriginal: z.boolean().optional(),
  sourceNote: z.string().trim().max(240).optional(),
  published: z.boolean().optional(),
  restore: z.boolean().optional(),
});

export function sanitizeQuestionPayload(
  input: Record<string, unknown>
): Record<string, unknown> {
  const out: Record<string, unknown> = { ...input };

  if (typeof out.title === "string") {
    out.title = sanitizeMathContent(out.title);
  }
  if (typeof out.statement === "string") {
    out.statement = sanitizeMathContent(out.statement);
  }
  if (typeof out.level === "string") {
    out.level = sanitizeText(out.level);
  }
  if (typeof out.topic === "string") {
    out.topic = sanitizeText(out.topic);
  }
  if (typeof out.subtopic === "string") {
    out.subtopic = sanitizeText(out.subtopic).toLowerCase();
  }
  if (typeof out.competency === "string") {
    out.competency = sanitizeText(out.competency).toUpperCase();
  }
  if (typeof out.hint === "string") {
    out.hint = sanitizeMathContent(out.hint);
  }
  if (typeof out.authorSolution === "string") {
    out.authorSolution = sanitizeMathContent(out.authorSolution);
  }
  if (typeof out.sourceNote === "string") {
    out.sourceNote = sanitizeText(out.sourceNote);
  }
  if (typeof out.correctOption === "string") {
    out.correctOption = out.correctOption.trim().toUpperCase();
  }
  if (out.correctOption === null) {
    out.correctOption = "";
  }
  if (Array.isArray(out.options)) {
    out.options = out.options.map((opt) => {
      const o = opt as { label: string; text: string };
      return {
        label: sanitizeText(o.label).toUpperCase(),
        text: sanitizeMathContent(o.text),
      };
    });
  }
  if (out.figure && typeof out.figure === "object") {
    const fig = out.figure as { url: string; alt: string; caption?: string };
    out.figure = {
      url: fig.url.trim(),
      alt: sanitizeText(fig.alt),
      caption: fig.caption ? sanitizeText(fig.caption) : "",
    };
  }

  return out;
}
