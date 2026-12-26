import { z } from "zod";

export const STUDY_TIMEZONE = "America/Sao_Paulo";
export const STUDY_TRACK_STATUSES = ["active", "paused", "completed"] as const;

export const MAX_TRACK_PROGRESS_ENTRIES = 30;
export const MAX_COMPLETED_STEPS_PER_TRACK = 150;
export const MAX_STUDY_ACTIVITY_DATES = 400;

export const DEFAULT_STUDY_GOALS = {
  weeklyQuestionsTarget: 10,
  weeklyVideosTarget: 2,
  weeklyModulesTarget: 1,
  timezone: STUDY_TIMEZONE,
} as const;

export const studyDateKeySchema = z
  .string()
  .trim()
  .regex(/^\d{4}-\d{2}-\d{2}$/, "Data de estudo inválida.");

export const trackProgressEntrySchema = z.object({
  trackId: z
    .string()
    .trim()
    .min(2, "ID de trilha inválido.")
    .max(64, "ID de trilha muito longo.")
    .regex(/^[a-z0-9-]+$/, "ID de trilha inválido."),
  status: z.enum(STUDY_TRACK_STATUSES),
  completedStepIds: z
    .array(
      z
        .string()
        .trim()
        .min(2)
        .max(80)
        .regex(/^[a-zA-Z0-9_-]+$/, "ID de etapa inválido.")
    )
    .max(MAX_COMPLETED_STEPS_PER_TRACK)
    .default([]),
  startedAt: z
    .string()
    .max(40)
    .refine((value) => !Number.isNaN(Date.parse(value)), {
      message: "Data de início inválida.",
    })
    .optional(),
  updatedAt: z
    .string()
    .max(40)
    .refine((value) => !Number.isNaN(Date.parse(value)), {
      message: "Data de atualização inválida.",
    })
    .optional(),
  lastActivityAt: z
    .string()
    .max(40)
    .refine((value) => !Number.isNaN(Date.parse(value)), {
      message: "Data da última atividade inválida.",
    })
    .nullable()
    .optional(),
});

export const studyGoalsSchema = z.object({
  weeklyQuestionsTarget: z.number().int().min(1).max(200).default(10),
  weeklyVideosTarget: z.number().int().min(1).max(50).default(2),
  weeklyModulesTarget: z.number().int().min(1).max(20).default(1),
  timezone: z.string().trim().max(64).default(STUDY_TIMEZONE),
});

export const studyTracksSyncSchema = z.object({
  tracks: z
    .array(trackProgressEntrySchema)
    .max(MAX_TRACK_PROGRESS_ENTRIES)
    .optional(),
  goals: studyGoalsSchema.optional(),
  activityDates: z
    .array(studyDateKeySchema)
    .max(MAX_STUDY_ACTIVITY_DATES)
    .optional(),
});

export function getStudyDateKey(dateInput: Date = new Date()): string {
  try {
    return new Intl.DateTimeFormat("en-CA", {
      timeZone: STUDY_TIMEZONE,
      year: "numeric",
      month: "2-digit",
      day: "2-digit",
    }).format(dateInput);
  } catch {
    return dateInput.toISOString().slice(0, 10);
  }
}

export function normalizeStudyActivityDates(
  dates: string[],
  now: Date = new Date()
): string[] {
  const todayKey = getStudyDateKey(now);
  const valid = new Set<string>();
  for (const raw of dates) {
    const trimmed = raw.trim();
    if (/^\d{4}-\d{2}-\d{2}$/.test(trimmed) && trimmed <= todayKey) {
      valid.add(trimmed);
    }
  }
  return Array.from(valid).sort().slice(-MAX_STUDY_ACTIVITY_DATES);
}
