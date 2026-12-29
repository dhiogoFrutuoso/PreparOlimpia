import mongoose, { type InferSchemaType } from "mongoose";

export const SIMULADO_OLYMPIADS = [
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
  "misto",
] as const;

export const SIMULADO_DIFFICULTIES = [
  "todas",
  "facil",
  "medio",
  "dificil",
] as const;

const simuladoAnswerSchema = new mongoose.Schema(
  {
    questionId: { type: String, required: true, trim: true, maxlength: 64 },
    selectedOption: { type: String, trim: true, maxlength: 4, default: "" },
    correct: { type: Boolean, required: true },
    topic: { type: String, required: true, trim: true, maxlength: 80 },
    difficulty: {
      type: String,
      enum: ["facil", "medio", "dificil"],
      required: true,
    },
  },
  { _id: false }
);

const simuladoTopicBreakdownSchema = new mongoose.Schema(
  {
    topic: { type: String, required: true, trim: true, maxlength: 80 },
    total: { type: Number, required: true, min: 1 },
    correct: { type: Number, required: true, min: 0 },
    accuracyPercent: { type: Number, required: true, min: 0, max: 100 },
  },
  { _id: false }
);

const simuladoDifficultyBreakdownSchema = new mongoose.Schema(
  {
    difficulty: {
      type: String,
      enum: ["facil", "medio", "dificil"],
      required: true,
    },
    total: { type: Number, required: true, min: 1 },
    correct: { type: Number, required: true, min: 0 },
    accuracyPercent: { type: Number, required: true, min: 0, max: 100 },
  },
  { _id: false }
);

const simuladoAttemptSchema = new mongoose.Schema(
  {
    userId: {
      type: mongoose.Schema.Types.ObjectId,
      ref: "User",
      required: true,
      index: true,
    },
    title: { type: String, required: true, trim: true, maxlength: 140 },
    olympiad: {
      type: String,
      enum: SIMULADO_OLYMPIADS,
      required: true,
      index: true,
    },
    level: { type: String, trim: true, maxlength: 60, default: "" },
    difficulty: {
      type: String,
      enum: SIMULADO_DIFFICULTIES,
      default: "todas",
    },
    questionIds: { type: [String], required: true },
    answers: { type: [simuladoAnswerSchema], default: [] },
    totalQuestions: { type: Number, required: true, min: 1, max: 50 },
    correctCount: { type: Number, required: true, min: 0 },
    accuracyPercent: { type: Number, required: true, min: 0, max: 100 },
    timerEnabled: { type: Boolean, default: false },
    timeLimitSeconds: { type: Number, default: null },
    elapsedSeconds: { type: Number, default: 0, min: 0 },
    byTopic: { type: [simuladoTopicBreakdownSchema], default: [] },
    byDifficulty: { type: [simuladoDifficultyBreakdownSchema], default: [] },
    completedAt: { type: Date, default: Date.now, index: true },
  },
  {
    timestamps: true,
  }
);

simuladoAttemptSchema.index({ userId: 1, completedAt: -1 });

export type SimuladoAttemptDocument = InferSchemaType<typeof simuladoAttemptSchema>;
export const SimuladoAttempt = mongoose.model(
  "SimuladoAttempt",
  simuladoAttemptSchema
);
