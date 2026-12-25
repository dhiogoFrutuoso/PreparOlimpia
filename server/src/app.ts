import cors from "cors";
import express, { type NextFunction, type Request, type Response } from "express";
import helmet from "helmet";
import { env } from "./config/env.js";
import { authRouter } from "./routes/auth.js";
import { examQuestionsRouter } from "./routes/examQuestions.js";
import { healthRouter } from "./routes/health.js";
import { olympiadsRouter } from "./routes/olympiads.js";
import { questionsRouter } from "./routes/questions.js";

export const app = express();

app.use(helmet());
app.use(
  cors({
    origin(origin, callback) {
      // Allow same-origin / server-to-server requests (no Origin header)
      if (!origin) {
        callback(null, true);
        return;
      }
      if (env.clientOrigins.includes(origin)) {
        callback(null, true);
        return;
      }
      callback(null, false);
    },
    credentials: true,
  })
);
app.use(express.json({ limit: "1mb" }));

app.use("/api/health", healthRouter);
app.use("/api/olympiads", olympiadsRouter);
app.use("/api/exam-questions", examQuestionsRouter);
app.use("/api/auth", authRouter);
app.use("/api/questions", questionsRouter);

app.use("/api", (_req, res) => {
  res.status(404).json({ error: "Rota não encontrada." });
});

app.use((err: Error, _req: Request, res: Response, _next: NextFunction) => {
  console.error("[API Error]", err.message);
  res.status(500).json({ error: "Erro interno no servidor." });
});

export default app;
