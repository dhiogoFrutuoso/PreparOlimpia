import cors from "cors";
import express, { type NextFunction, type Request, type Response } from "express";
import helmet from "helmet";
import { connectDatabase } from "./config/db.js";
import { env } from "./config/env.js";
import { authRouter } from "./routes/auth.js";
import { healthRouter } from "./routes/health.js";
import { olympiadsRouter } from "./routes/olympiads.js";
import { questionsRouter } from "./routes/questions.js";

const app = express();

app.use(helmet());
app.use(
  cors({
    origin: env.clientOrigin,
    credentials: true,
  })
);
app.use(express.json({ limit: "1mb" }));

app.use("/api/health", healthRouter);
app.use("/api/olympiads", olympiadsRouter);
app.use("/api/auth", authRouter);
app.use("/api/questions", questionsRouter);

app.use((_req, res) => {
  res.status(404).json({ error: "Rota não encontrada." });
});

app.use((err: Error, _req: Request, res: Response, _next: NextFunction) => {
  console.error("[API Error]", err.message);
  res.status(500).json({ error: "Erro interno no servidor." });
});

async function start() {
  await connectDatabase();
  app.listen(env.port, () => {
    console.log(`[PreparOlímpia API] Rodando em http://localhost:${env.port}`);
  });
}

start();
