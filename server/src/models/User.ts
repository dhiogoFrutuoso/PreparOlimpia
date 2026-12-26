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

const videoProgressEntrySchema = new mongoose.Schema(
  {
    videoId: {
      type: String,
      required: true,
      trim: true,
      maxlength: 64,
    },
    watched: {
      type: Boolean,
      default: false,
    },
    saved: {
      type: Boolean,
      default: false,
    },
    updatedAt: {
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
    nickname: {
      type: String,
      trim: true,
      maxlength: 40,
      default: "",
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
    tokenVersion: {
      type: Number,
      default: 0,
      required: true,
    },
    failedLoginAttempts: {
      type: Number,
      default: 0,
      select: false,
    },
    lockUntil: {
      type: Date,
      default: null,
      select: false,
    },
    emailVerified: {
      type: Boolean,
      default: false,
      required: true,
    },
    emailVerifyTokenHash: {
      type: String,
      default: null,
      select: false,
    },
    emailVerifyExpiresAt: {
      type: Date,
      default: null,
      select: false,
    },
    passwordResetTokenHash: {
      type: String,
      default: null,
      select: false,
    },
    passwordResetExpiresAt: {
      type: Date,
      default: null,
      select: false,
    },
    lastPasswordChangedAt: {
      type: Date,
      default: null,
    },
    completedChecklistKeys: {
      type: [String],
      default: [],
    },
    questionProgress: {
      type: [questionProgressEntrySchema],
      default: [],
    },
    videoProgress: {
      type: [videoProgressEntrySchema],
      default: [],
    },
  },
  {
    timestamps: true,
  }
);

export type UserDocument = InferSchemaType<typeof userSchema>;
export const User = mongoose.model("User", userSchema);
