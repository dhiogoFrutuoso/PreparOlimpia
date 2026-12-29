import cookieParser from "cookie-parser";
import cors from "cors";
import express, { type NextFunction, type Request, type Response } from "express";
import helmet from "helmet";
import { env } from "./config/env.js";
import { isAllowedOrigin } from "./lib/security.js";
import { captureServerException, initSentry } from "./lib/sentry.js";
import { requireAuth, requireDatabase, requireRole } from "./middleware/auth.js";
import { requireSameOriginCsrf } from "./middleware/csrf.js";
import { emitStructuredLog, getSafeLogPath, requestLogger } from "./middleware/requestLogger.js";
import { adminRouter } from "./routes/admin.js";
import { authRouter } from "./routes/auth.js";
import { contactRouter } from "./routes/contact.js";
import { examQuestionsRouter } from "./routes/examQuestions.js";
import { healthRouter } from "./routes/health.js";
import { olympiadsRouter } from "./routes/olympiads.js";
import { questionsRouter } from "./routes/questions.js";
import { simuladosRouter } from "./routes/simulados.js";
import { videosRouter } from "./routes/videos.js";

initSentry();

export const app = express();

app.set("trust proxy", 1);
app.disable("x-powered-by");
app.use(requestLogger);

app.use(
  helmet({
    contentSecurityPolicy: {
      directives: {
        defaultSrc: ["'self'"],
        scriptSrc: ["'self'", "https://challenges.cloudflare.com"],
        styleSrc: ["'self'", "'unsafe-inline'", "https://fonts.googleapis.com"],
        fontSrc: ["'self'", "https://fonts.gstatic.com", "data:"],
        imgSrc: ["'self'", "data:", "https:"],
        connectSrc: ["'self'", "https://challenges.cloudflare.com"],
        frameSrc: [
          "https://challenges.cloudflare.com",
          "https://www.youtube-nocookie.com",
          "https://www.youtube.com",
        ],
        objectSrc: ["'none'"],
        baseUri: ["'self'"],
        frameAncestors: ["'none'"],
        formAction: ["'self'"],
      },
    },
    strictTransportSecurity: env.isProduction
      ? {
          maxAge: 31536000,
          includeSubDomains: true,
          preload: true,
        }
      : false,
    referrerPolicy: { policy: "strict-origin-when-cross-origin" },
    xContentTypeOptions: true,
    frameguard: { action: "deny" },
  })
);

app.use((_req, res, next) => {
  res.setHeader(
    "Permissions-Policy",
    "camera=(), microphone=(), geolocation=(), payment=(), usb=()"
  );
  next();
});

app.use(
  cors({
    origin(origin, callback) {
      // Allow same-origin / server-to-server requests (no Origin header)
      if (!origin) {
        callback(null, true);
        return;
      }
      if (isAllowedOrigin(origin)) {
        callback(null, true);
        return;
      }
      callback(null, false);
    },
    credentials: true,
    methods: ["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"],
    allowedHeaders: ["Content-Type", "Authorization"],
    exposedHeaders: ["Content-Disposition"],
  })
);

app.use(cookieParser());
app.use("/api", (_req, res, next) => {
  res.setHeader("Cache-Control", "no-store");
  next();
});
app.use("/api", requireSameOriginCsrf);
// Parser ampliado exclusivamente para upload autenticado de figuras geométricas (Cloudinary)
app.post(
  "/api/admin/questions/upload-image",
  requireDatabase,
  requireAuth,
  requireRole("admin"),
  express.json({ limit: "3mb" })
);
app.use(express.json({ limit: "256kb" }));

app.use("/api/health", healthRouter);
app.use("/api/olympiads", olympiadsRouter);
app.use("/api/exam-questions", examQuestionsRouter);
app.use("/api/auth", authRouter);
app.use("/api/contact", contactRouter);
app.use("/api/questions", questionsRouter);
app.use("/api/videos", videosRouter);
app.use("/api/simulados", simuladosRouter);
app.use("/api/admin", adminRouter);

app.use("/api", (_req, res) => {
  res.status(404).json({ error: "Rota não encontrada." });
});

app.use((err: Error, req: Request, res: Response, _next: NextFunction) => {
  const requestId =
    typeof res.locals.requestId === "string" ? res.locals.requestId : undefined;
  const method = req.method.toUpperCase();
  const safePath = getSafeLogPath(req.originalUrl || req.url);

  captureServerException(err, {
    requestId,
    method,
    path: safePath,
    status: 500,
  });

  emitStructuredLog({
    timestamp: new Date().toISOString(),
    level: "error",
    event: "api_error",
    env: env.appEnv,
    requestId,
    method,
    path: safePath,
    status: 500,
    errorName: err.name || "Error",
    message: err.message || "Erro interno no servidor.",
  });
  res.status(500).json({ error: "Erro interno no servidor." });
});

export default app;
