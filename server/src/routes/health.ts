import { Router } from "express";
import { isDatabaseConnected } from "../config/db.js";
import { env } from "../config/env.js";

export const healthRouter = Router();

healthRouter.get("/", (_req, res) => {
  res.json({
    status: "ok",
    service: "preparolimpia-api",
    database: isDatabaseConnected() ? "connected" : "disconnected",
    authConfigured: Boolean(env.jwtSecret),
    timestamp: new Date().toISOString(),
  });
});
