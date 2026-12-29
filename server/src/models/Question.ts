import mongoose, { type InferSchemaType } from "mongoose";

const optionSchema = new mongoose.Schema(
  {
    label: { type: String, required: true, trim: true }, // A, B, C, D, E
    text: { type: String, required: true, trim: true },
  },
  { _id: false }
);

const figureSchema = new mongoose.Schema(
  {
    url: { type: String, required: true, trim: true, maxlength: 1000 },
    alt: { type: String, required: true, trim: true, maxlength: 240 },
    caption: { type: String, trim: true, maxlength: 240, default: "" },
  },
  { _id: false }
);

const questionSchema = new mongoose.Schema(
  {
    title: { type: String, required: true, trim: true, maxlength: 140 },
    statement: { type: String, required: true, trim: true },
    olympiad: {
      type: String,
      enum: [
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
      ],
      required: true,
      index: true,
    },
    level: { type: String, required: true, trim: true, index: true },
    topic: { type: String, required: true, trim: true, index: true },
    subtopic: { type: String, trim: true, default: "", index: true },
    competency: { type: String, trim: true, default: "", index: true },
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
    hint: { type: String, trim: true, default: "" },
    authorSolution: { type: String, trim: true, default: "" },
    figure: { type: figureSchema, default: null },
    isOriginal: { type: Boolean, default: true },
    sourceNote: {
      type: String,
      trim: true,
      default: "Questão autoral PreparOlímpia.",
    },
    published: { type: Boolean, default: false, index: true },
    deletedAt: { type: Date, default: null, index: true },
    createdBy: { type: mongoose.Schema.Types.ObjectId, ref: "User", required: true },
  },
  {
    timestamps: true,
  }
);

questionSchema.index({
  published: 1,
  deletedAt: 1,
  olympiad: 1,
  topic: 1,
  level: 1,
  difficulty: 1,
  createdAt: -1,
});

export type QuestionDocument = InferSchemaType<typeof questionSchema>;
export const Question = mongoose.model("Question", questionSchema);
