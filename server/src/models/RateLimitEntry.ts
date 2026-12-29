import mongoose, { type InferSchemaType } from "mongoose";

const rateLimitEntrySchema = new mongoose.Schema(
  {
    key: {
      type: String,
      required: true,
      unique: true,
      maxlength: 256,
    },
    totalHits: {
      type: Number,
      required: true,
      min: 0,
      default: 0,
    },
    resetTime: {
      type: Date,
      required: true,
    },
  },
  {
    versionKey: false,
  }
);

// Remove automaticamente janelas expiradas no MongoDB (TTL).
rateLimitEntrySchema.index({ resetTime: 1 }, { expireAfterSeconds: 0 });

export type RateLimitEntryDocument = InferSchemaType<typeof rateLimitEntrySchema>;
export const RateLimitEntry = mongoose.model(
  "RateLimitEntry",
  rateLimitEntrySchema
);
