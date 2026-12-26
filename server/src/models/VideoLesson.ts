import mongoose, { type InferSchemaType } from "mongoose";

export const VIDEO_PLATFORMS = [
  "portal-obmep",
  "youtube",
  "khan-academy",
  "outro",
] as const;

export const VIDEO_FORMATS = ["aula", "curso"] as const;

export const VIDEO_DIFFICULTIES = ["facil", "medio", "dificil"] as const;

export const VIDEO_AREAS = ["matematica", "astronomia", "astronautica"] as const;

export const VIDEO_OLYMPIADS = [
  "mandacaru",
  "canguru",
  "obmep",
  "obm",
  "cactus",
  "omif",
  "enem",
  "vestibulares",
  "concursos",
  "oba",
  "obafog",
  "geral",
] as const;

export const VIDEO_DURATION_BUCKETS = ["curta", "media", "longa"] as const;

const videoLessonSchema = new mongoose.Schema(
  {
    title: { type: String, required: true, trim: true, maxlength: 160 },
    description: { type: String, trim: true, maxlength: 600, default: "" },
    url: { type: String, required: true, trim: true, maxlength: 1000 },
    platform: {
      type: String,
      enum: VIDEO_PLATFORMS,
      required: true,
      index: true,
    },
    author: { type: String, required: true, trim: true, maxlength: 120 },
    authorUrl: { type: String, trim: true, maxlength: 1000, default: "" },
    area: {
      type: String,
      enum: VIDEO_AREAS,
      default: "matematica",
      index: true,
    },
    topic: { type: String, required: true, trim: true, index: true },
    olympiads: {
      type: [String],
      default: [],
      index: true,
    },
    difficulty: {
      type: String,
      enum: VIDEO_DIFFICULTIES,
      default: "medio",
      index: true,
    },
    format: {
      type: String,
      enum: VIDEO_FORMATS,
      default: "aula",
      index: true,
    },
    durationMinutes: {
      type: Number,
      required: true,
      min: 1,
      max: 3000,
    },
    language: { type: String, trim: true, default: "pt-BR", maxlength: 20 },
    published: { type: Boolean, default: true, index: true },
  },
  {
    timestamps: true,
  }
);

videoLessonSchema.index(
  { title: 1, topic: 1, platform: 1 },
  { unique: true }
);

videoLessonSchema.index({
  published: 1,
  topic: 1,
  difficulty: 1,
  platform: 1,
  format: 1,
  durationMinutes: 1,
});

export type VideoLessonDocument = InferSchemaType<typeof videoLessonSchema>;
export const VideoLesson = mongoose.model("VideoLesson", videoLessonSchema);
