import { Router } from "express";
import { connectDatabase, isDatabaseConnected } from "../config/db.js";
import { env } from "../config/env.js";

export const healthRouter = Router();

healthRouter.get("/", async (_req, res) => {
  if (!isDatabaseConnected() && env.mongodbUri) {
    await connectDatabase();
  }

  res.json({
    status: "ok",
    service: "preparolimpia-api",
    env: env.appEnv,
    database: isDatabaseConnected() ? "connected" : "disconnected",
    authConfigured: Boolean(env.jwtSecret),
    runtime: env.isVercel ? "vercel-serverless" : "node",
    timestamp: new Date().toISOString(),
  });
});
