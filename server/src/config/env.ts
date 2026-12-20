import dotenv from "dotenv";

dotenv.config();

const rawOrigins = (process.env.CLIENT_ORIGIN || "http://localhost:5173")
  .split(",")
  .map((origin) => origin.trim())
  .filter(Boolean);

if (process.env.VERCEL_URL) {
  rawOrigins.push(`https://${process.env.VERCEL_URL}`);
}

export const env = {
  port: Number(process.env.PORT) || 4000,
  clientOrigins: rawOrigins,
  mongodbUri: (process.env.MONGODB_URI || "").trim(),
  jwtSecret: (process.env.JWT_SECRET || "").trim(),
  jwtExpiresIn: process.env.JWT_EXPIRES_IN || "7d",
  isVercel: Boolean(process.env.VERCEL),
};
