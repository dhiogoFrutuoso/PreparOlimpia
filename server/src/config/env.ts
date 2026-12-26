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

export const env = {
  port: Number(process.env.PORT) || 4000,
  nodeEnv,
  isVercel,
  isProduction: nodeEnv === "production" || isVercel,
  clientOrigins: Array.from(new Set(rawOrigins)),
  mongodbUri: (process.env.MONGODB_URI || "").trim(),
  jwtSecret: (process.env.JWT_SECRET || "").trim(),
  jwtExpiresIn: (process.env.JWT_EXPIRES_IN || "7d").trim(),
  authCookieName: "preparolimpia_session",
  turnstileSecretKey: (process.env.TURNSTILE_SECRET_KEY || "").trim(),
};
