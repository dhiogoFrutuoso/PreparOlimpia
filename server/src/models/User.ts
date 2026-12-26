import mongoose, { type InferSchemaType } from "mongoose";

const questionProgressEntrySchema = new mongoose.Schema(
  {
    questionId: {
      type: String,
      required: true,
      trim: true,
      maxlength: 64,
    },
    selectedOption: {
      type: String,
      trim: true,
      maxlength: 4,
    },
    correct: {
      type: Boolean,
      required: true,
    },
    selfAssessed: {
      type: Boolean,
      default: false,
    },
    answeredAt: {
      type: Date,
      default: Date.now,
    },
  },
  { _id: false }
);

const userSchema = new mongoose.Schema(
  {
    name: {
      type: String,
      required: true,
      trim: true,
      minlength: 2,
      maxlength: 100,
    },
    email: {
      type: String,
      required: true,
      unique: true,
      lowercase: true,
      trim: true,
    },
    passwordHash: {
      type: String,
      required: true,
      select: false,
    },
    role: {
      type: String,
      enum: ["student", "admin"],
      default: "student",
      required: true,
    },
    completedChecklistKeys: {
      type: [String],
      default: [],
    },
    questionProgress: {
      type: [questionProgressEntrySchema],
      default: [],
    },
  },
  {
    timestamps: true,
  }
);

export type UserDocument = InferSchemaType<typeof userSchema>;
export const User = mongoose.model("User", userSchema);
