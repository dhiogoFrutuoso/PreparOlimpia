import mongoose, { type InferSchemaType } from "mongoose";

const optionSchema = new mongoose.Schema(
  {
    label: { type: String, required: true, trim: true }, // A, B, C, D, E
    text: { type: String, required: true, trim: true },
  },
  { _id: false }
);

const questionSchema = new mongoose.Schema(
  {
    title: { type: String, required: true, trim: true, maxlength: 140 },
    statement: { type: String, required: true, trim: true },
    olympiad: {
      type: String,
      enum: ["mandacaru", "canguru", "obmep", "obm", "geral"],
      required: true,
      index: true,
    },
    level: { type: String, required: true, trim: true, index: true },
    topic: { type: String, required: true, trim: true, index: true },
    difficulty: {
      type: String,
      enum: ["facil", "medio", "dificil"],
      default: "medio",
      index: true,
    },
    type: {
      type: String,
      enum: ["multipla_escolha", "dissertativa"],
      default: "multipla_escolha",
    },
    options: { type: [optionSchema], default: [] },
    correctOption: { type: String, trim: true },
    authorSolution: { type: String, trim: true, default: "" },
    isOriginal: { type: Boolean, default: true },
    sourceNote: {
      type: String,
      trim: true,
      default: "Questão autoral da equipe PreparOlímpia.",
    },
    published: { type: Boolean, default: false, index: true },
    createdBy: { type: mongoose.Schema.Types.ObjectId, ref: "User", required: true },
  },
  {
    timestamps: true,
  }
);

export type QuestionDocument = InferSchemaType<typeof questionSchema>;
export const Question = mongoose.model("Question", questionSchema);
