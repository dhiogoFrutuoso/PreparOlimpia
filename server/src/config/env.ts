import dotenv from "dotenv";

dotenv.config();

const rawOrigins = (process.env.CLIENT_ORIGIN || "http://localhost:5173")
  .split(",")
  .map((origin) => origin.trim().replace(/\/+$/, ""))
  .filter(Boolean);

if (process.env.VERCEL_URL) {
  rawOrigins.push(`https://${process.env.VERCEL_URL.trim().replace(/\/+$/, "")}`);
}

const nodeEnv = (process.env.NODE_ENV || "development").trim();
const isVercel = Boolean(process.env.VERCEL);
const vercelEnv = (process.env.VERCEL_ENV || "").trim().toLowerCase();
const appEnv: "development" | "preview" | "production" =
  vercelEnv === "production"
    ? "production"
    : vercelEnv === "preview"
      ? "preview"
      : nodeEnv === "production"
        ? "production"
        : "development";
const resendApiKey = (process.env.RESEND_API_KEY || process.env.EMAIL_API_KEY || "").trim();
const emailFrom = (process.env.EMAIL_FROM || "").trim();
const rawEmailProvider = (process.env.EMAIL_PROVIDER || "").trim().toLowerCase();
const emailProvider: "resend" | "none" =
  rawEmailProvider === "resend" || (!rawEmailProvider && resendApiKey && emailFrom)
    ? "resend"
    : "none";

export const env = {
  port: Number(process.env.PORT) || 4000,
  nodeEnv,
  appEnv,
  isVercel,
  isProduction: nodeEnv === "production" || isVercel,
  logRequests:
    process.env.LOG_REQUESTS !== undefined
      ? process.env.LOG_REQUESTS !== "false"
      : nodeEnv !== "test",
  sentryDsn: (process.env.SENTRY_DSN || "").trim(),
  clientOrigins: Array.from(new Set(rawOrigins)),
  appBaseUrl: (process.env.APP_BASE_URL || rawOrigins[0] || "http://localhost:5173")
    .trim()
    .replace(/\/+$/, ""),
  mongodbUri: (process.env.MONGODB_URI || "").trim(),
  jwtSecret: (process.env.JWT_SECRET || "").trim(),
  jwtExpiresIn: (process.env.JWT_EXPIRES_IN || "7d").trim(),
  authCookieName: "preparolimpia_session",
  turnstileSecretKey: (process.env.TURNSTILE_SECRET_KEY || "").trim(),
  emailProvider,
  emailApiKey: resendApiKey,
  emailFrom,
  emailDebugLog: process.env.EMAIL_DEBUG_LOG === "true",
  passwordResetExpiresMinutes: Number(process.env.PASSWORD_RESET_EXPIRES_MINUTES) || 30,
  emailVerifyExpiresHours: Number(process.env.EMAIL_VERIFY_EXPIRES_HOURS) || 24,
  cloudinaryCloudName: (process.env.CLOUDINARY_CLOUD_NAME || "").trim(),
  cloudinaryApiKey: (process.env.CLOUDINARY_API_KEY || "").trim(),
  cloudinaryApiSecret: (process.env.CLOUDINARY_API_SECRET || "").trim(),
  cloudinaryFolder: (process.env.CLOUDINARY_FOLDER || "preparolimpia/questions")
    .trim()
    .replace(/^\/+|\/+$/g, ""),
};
