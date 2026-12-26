import mongoose, { type InferSchemaType } from "mongoose";

export const PAST_EXAM_OLYMPIADS = [
  "mandacaru",
  "canguru",
  "obmep",
  "obm",
  "cactus",
  "omif",
  "oba",
  "obafog",
] as const;

export type PastExamOlympiad = (typeof PAST_EXAM_OLYMPIADS)[number];

const pastExamSchema = new mongoose.Schema(
  {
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
    edition: {
      type: String,
      trim: true,
      default: "",
    },
    phase: {
      type: String,
      required: true,
      trim: true,
      index: true,
    },
    level: {
      type: String,
      required: true,
      trim: true,
      index: true,
    },
    variant: {
      type: String,
      trim: true,
      default: "",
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
      required: true,
      trim: true,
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

pastExamSchema.index(
  { olympiad: 1, year: 1, phase: 1, level: 1, variant: 1 },
  { unique: true }
);
pastExamSchema.index({ olympiad: 1, year: -1, phase: 1, level: 1 });

export type PastExamDocument = InferSchemaType<typeof pastExamSchema>;
export const PastExam = mongoose.model("PastExam", pastExamSchema);
