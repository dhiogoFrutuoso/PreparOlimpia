import mongoose, { type InferSchemaType } from "mongoose";
import { PAST_EXAM_OLYMPIADS } from "./PastExam.js";

export const EXAM_AREAS = ["matematica", "astronomia", "astronautica"] as const;

export const MATH_TOPICS = [
  "algebra",
  "geometria",
  "combinatoria",
  "teoria-dos-numeros",
  "logica",
  "probabilidade-estatistica",
] as const;

export const OBA_TOPICS = [
  "astronomia-base",
  "astronomia-aprofundamento",
  "astronomia-ensino-medio",
  "astronautica-base",
  "astronautica-aprofundamento",
  "astronautica-ensino-medio",
] as const;

export const ALL_EXAM_TOPICS = [...MATH_TOPICS, ...OBA_TOPICS] as const;

export const QUESTION_DIFFICULTIES = ["facil", "medio", "dificil"] as const;

export type ExamArea = (typeof EXAM_AREAS)[number];
export type MathTopicSlug = (typeof MATH_TOPICS)[number];
export type ObaTopicSlug = (typeof OBA_TOPICS)[number];
export type ExamTopicSlug = (typeof ALL_EXAM_TOPICS)[number];
export type QuestionDifficulty = (typeof QUESTION_DIFFICULTIES)[number];

const examQuestionTagSchema = new mongoose.Schema(
  {
    pastExamId: {
      type: mongoose.Schema.Types.ObjectId,
      ref: "PastExam",
      default: null,
    },
    area: {
      type: String,
      enum: EXAM_AREAS,
      default: "matematica",
      index: true,
    },
    olympiad: {
      type: String,
      enum: PAST_EXAM_OLYMPIADS,
      required: true,
      index: true,
    },
    year: {
      type: Number,
      required: true,
      min: 1979,
      max: 2100,
      index: true,
    },
    phase: {
      type: String,
      required: true,
      trim: true,
      default: "1ª Fase",
    },
    level: {
      type: String,
      required: true,
      trim: true,
      index: true,
    },
    questionNumber: {
      type: Number,
      required: true,
      min: 1,
      max: 100,
    },
    title: {
      type: String,
      required: true,
      trim: true,
      maxlength: 160,
    },
    summary: {
      type: String,
      trim: true,
      maxlength: 400,
      default: "",
    },
    topic: {
      type: String,
      enum: ALL_EXAM_TOPICS,
      required: true,
      index: true,
    },
    subtopics: {
      type: [String],
      default: [],
      index: true,
    },
    difficulty: {
      type: String,
      enum: QUESTION_DIFFICULTIES,
      required: true,
      default: "medio",
      index: true,
    },
    examPdfUrl: {
      type: String,
      required: true,
      trim: true,
    },
    answerKeyUrl: {
      type: String,
      trim: true,
      default: "",
    },
    solutionUrl: {
      type: String,
      trim: true,
      default: "",
    },
    officialPortalUrl: {
      type: String,
      trim: true,
      default: "",
    },
    published: {
      type: Boolean,
      default: true,
      index: true,
    },
  },
  {
    timestamps: true,
  }
);

examQuestionTagSchema.index(
  { olympiad: 1, year: 1, phase: 1, level: 1, questionNumber: 1 },
  { unique: true }
);
examQuestionTagSchema.index({ topic: 1, olympiad: 1, year: -1, difficulty: 1 });
examQuestionTagSchema.index({ area: 1, topic: 1, olympiad: 1, year: -1, difficulty: 1 });

export type ExamQuestionTagDocument = InferSchemaType<typeof examQuestionTagSchema>;
export const ExamQuestionTag = mongoose.model("ExamQuestionTag", examQuestionTagSchema);
