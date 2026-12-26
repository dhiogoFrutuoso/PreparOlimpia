import mongoose, { type InferSchemaType } from "mongoose";

export const CONTACT_SUBJECTS = [
  "duvida",
  "sugestao",
  "erro-questao",
  "link-quebrado",
  "takedown",
  "privacidade-lgpd",
  "outro",
] as const;

export const CONTACT_STATUSES = [
  "new",
  "in_review",
  "resolved",
  "reviewed",
] as const;

export type ContactSubject = (typeof CONTACT_SUBJECTS)[number];
export type ContactStatus = (typeof CONTACT_STATUSES)[number];

const contactMessageSchema = new mongoose.Schema(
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
      lowercase: true,
      trim: true,
      maxlength: 160,
    },
    subject: {
      type: String,
      enum: CONTACT_SUBJECTS,
      default: "duvida",
      required: true,
    },
    message: {
      type: String,
      required: true,
      trim: true,
      minlength: 10,
      maxlength: 2000,
    },
    consentLgpd: {
      type: Boolean,
      required: true,
      default: true,
    },
    status: {
      type: String,
      enum: CONTACT_STATUSES,
      default: "new",
      required: true,
      index: true,
    },
    adminNote: {
      type: String,
      trim: true,
      maxlength: 1000,
      default: "",
    },
  },
  {
    timestamps: true,
  }
);

export type ContactMessageDocument = InferSchemaType<typeof contactMessageSchema>;
export const ContactMessage = mongoose.model("ContactMessage", contactMessageSchema);
