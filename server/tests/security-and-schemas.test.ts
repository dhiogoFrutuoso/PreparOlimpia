import assert from "node:assert/strict";
import { describe, it } from "node:test";

process.env.NODE_ENV = "test";
process.env.CLIENT_ORIGIN = "https://preparolimpia.vercel.app,http://localhost:5173";

const {
  generateOpaqueToken,
  hashOpaqueToken,
  isAllowedOrigin,
  isSafeFigureUrl,
  normalizeOrigin,
  parseDurationToMs,
  sanitizeMathContent,
  sanitizeText,
} = await import("../src/lib/security.js");

const {
  createQuestionSchema,
  questionFigureSchema,
  sanitizeQuestionPayload,
  updateQuestionSchema,
} = await import("../src/lib/questionSchemas.js");

const { buildRequestLogEntry, getSafeLogPath, resolveRequestId } = await import(
  "../src/middleware/requestLogger.js"
);

describe("security helpers", () => {
  it("normalizeOrigin and isAllowedOrigin enforce strict origin matching", () => {
    assert.equal(normalizeOrigin(" https://example.com/// "), "https://example.com");
    assert.equal(isAllowedOrigin("https://preparolimpia.vercel.app/"), true);
    assert.equal(isAllowedOrigin("http://localhost:5173"), true);
    assert.equal(isAllowedOrigin("https://evil.example.com"), false);
    assert.equal(isAllowedOrigin("https://preparolimpia.vercel.app.evil.com"), false);
    assert.equal(isAllowedOrigin(undefined), false);
  });

  it("sanitizeText strips HTML tags and control characters", () => {
    assert.equal(
      sanitizeText("  <b>Olá</b>\u0000 <script>alert(1)</script>mundo!  "),
      "Olá alert(1)mundo!"
    );
  });

  it("sanitizeMathContent preserves inequalities while removing dangerous HTML tags", () => {
    const raw =
      'Se $x < 5$ e $y > 2$, prove que <script>alert(1)</script><iframe src="x"></iframe><svg onload=1></svg>$x - y < 3$.\u0007';
    const cleaned = sanitizeMathContent(raw);
    assert.equal(cleaned.includes("$x < 5$"), true);
    assert.equal(cleaned.includes("$y > 2$"), true);
    assert.equal(cleaned.includes("$x - y < 3$"), true);
    assert.equal(/<script|<iframe|<svg/i.test(cleaned), false);
    assert.equal(cleaned.includes("\u0007"), false);
  });

  it("isSafeFigureUrl allows only safe local /figures/ paths and HTTPS URLs", () => {
    assert.equal(isSafeFigureUrl("/figures/triangulo-reto.svg"), true);
    assert.equal(isSafeFigureUrl("/figures/geo/poligono_1.webp"), true);
    assert.equal(isSafeFigureUrl("https://res.cloudinary.com/demo/image/upload/fig.png"), true);

    assert.equal(isSafeFigureUrl(""), false);
    assert.equal(isSafeFigureUrl("http://example.com/fig.png"), false);
    assert.equal(isSafeFigureUrl("javascript:alert(1)"), false);
    assert.equal(isSafeFigureUrl("data:image/svg+xml;base64,PHN2Zz4="), false);
    assert.equal(isSafeFigureUrl("/figures/../secret.svg"), false);
    assert.equal(isSafeFigureUrl("/figures/dir\\evil.svg"), false);
    assert.equal(isSafeFigureUrl("/figures/com espaco.svg"), false);
    assert.equal(isSafeFigureUrl("/figures/arquivo.exe"), false);
    assert.equal(isSafeFigureUrl("/images/other.png"), false);
  });

  it("generateOpaqueToken and hashOpaqueToken produce deterministic SHA-256 digests", () => {
    const token = generateOpaqueToken(32);
    assert.equal(token.length >= 40, true);
    const digestA = hashOpaqueToken(token);
    const digestB = hashOpaqueToken(token);
    assert.equal(digestA, digestB);
    assert.match(digestA, /^[a-f0-9]{64}$/);
    assert.notEqual(digestA, token);
  });

  it("parseDurationToMs handles s, m, h, d and invalid fallback", () => {
    assert.equal(parseDurationToMs("30s"), 30_000);
    assert.equal(parseDurationToMs("15m"), 900_000);
    assert.equal(parseDurationToMs("2h"), 7_200_000);
    assert.equal(parseDurationToMs("7d"), 604_800_000);
    assert.equal(parseDurationToMs("invalid"), 604_800_000);
  });
});

describe("question Zod schemas and sanitization", () => {
  it("accepts a valid multiple-choice question with safe figure", () => {
    const result = createQuestionSchema.safeParse({
      title: "Desigualdade linear",
      statement: "Determine os inteiros tais que $x < 5$ e $x > 1$.",
      olympiad: "obmep",
      level: "Nível 1",
      topic: "algebra",
      difficulty: "facil",
      type: "multipla_escolha",
      options: [
        { label: "a", text: "$2$" },
        { label: "b", text: "$2, 3$ e $4$" },
      ],
      correctOption: "b",
      figure: {
        url: "/figures/reta-numerica.svg",
        alt: "Reta numérica destacando os inteiros entre 1 e 5",
        caption: "Intervalo aberto",
      },
    });
    assert.equal(result.success, true);
    if (result.success) {
      const sanitized = sanitizeQuestionPayload(result.data) as {
        statement: string;
        correctOption: string;
        options: Array<{ label: string; text: string }>;
        figure: { alt: string; caption: string };
      };
      assert.equal(sanitized.statement.includes("$x < 5$"), true);
      assert.equal(sanitized.correctOption, "B");
      assert.equal(sanitized.options[0].label, "A");
      assert.equal(sanitized.figure.alt, "Reta numérica destacando os inteiros entre 1 e 5");
    }
  });

  it("rejects multiple-choice questions with fewer than 2 options or mismatched correctOption", () => {
    const fewOptions = createQuestionSchema.safeParse({
      title: "Questão incompleta",
      statement: "Enunciado válido com mais de dez caracteres.",
      olympiad: "canguru",
      level: "Nível B",
      topic: "logica",
      type: "multipla_escolha",
      options: [{ label: "A", text: "Única" }],
    });
    assert.equal(fewOptions.success, false);

    const mismatched = createQuestionSchema.safeParse({
      title: "Gabarito inválido",
      statement: "Enunciado válido com mais de dez caracteres.",
      olympiad: "canguru",
      level: "Nível B",
      topic: "logica",
      type: "multipla_escolha",
      options: [
        { label: "A", text: "Um" },
        { label: "B", text: "Dois" },
      ],
      correctOption: "E",
    });
    assert.equal(mismatched.success, false);
  });

  it("rejects unsafe figure URLs, missing alt, or extra strict keys", () => {
    assert.equal(
      questionFigureSchema.safeParse({
        url: "http://inseguro.com/fig.png",
        alt: "Descrição válida",
      }).success,
      false
    );
    assert.equal(
      questionFigureSchema.safeParse({
        url: "/figures/ok.svg",
        alt: "ab",
      }).success,
      false
    );
    assert.equal(
      questionFigureSchema.safeParse({
        url: "/figures/ok.svg",
        alt: "Descrição válida",
        extraField: "nope",
      }).success,
      false
    );
  });

  it("supports restore flag and null figure removal in updateQuestionSchema", () => {
    const parsed = updateQuestionSchema.safeParse({
      figure: null,
      restore: true,
      published: false,
    });
    assert.equal(parsed.success, true);
  });

  it("accepts Etapa 7 categories + oba (and rejects obafog) with subtopic and competency", () => {
    for (const olympiad of ["enem", "vestibulares", "concursos", "cactus", "omif", "oba"] as const) {
      const result = createQuestionSchema.safeParse({
        title: `Questão modelo ${olympiad}`,
        statement: "Enunciado autoral válido com mais de dez caracteres.",
        olympiad,
        level: "Ensino Médio",
        topic: "algebra",
        subtopic: "  FUNCOES  ",
        competency: "  c5 ",
        difficulty: "medio",
        type: "multipla_escolha",
        options: [
          { label: "A", text: "10" },
          { label: "B", text: "20" },
        ],
        correctOption: "A",
      });
      assert.equal(result.success, true, `Falhou para ${olympiad}`);
      if (result.success) {
        const sanitized = sanitizeQuestionPayload(result.data) as {
          subtopic: string;
          competency: string;
        };
        assert.equal(sanitized.subtopic, "funcoes");
        assert.equal(sanitized.competency, "C5");
      }
    }

    const obafogResult = createQuestionSchema.safeParse({
      title: "Questão OBAFOG não permitida",
      statement: "Enunciado autoral válido com mais de dez caracteres.",
      olympiad: "obafog",
      level: "Nível 3",
      topic: "astronautica-base",
      difficulty: "medio",
      type: "multipla_escolha",
      options: [
        { label: "A", text: "10" },
        { label: "B", text: "20" },
      ],
      correctOption: "A",
    });
    assert.equal(obafogResult.success, false);
  });
});

describe("structured request logger helpers", () => {
  it("strips query strings and hashes from logged paths to avoid leaking tokens/PII", () => {
    assert.equal(
      getSafeLogPath("/api/auth/verify-email?token=super-secret&email=a@b.com#frag"),
      "/api/auth/verify-email"
    );
    assert.equal(getSafeLogPath("api/questions?page=2"), "/api/questions");
  });

  it("validates incoming X-Request-Id or generates a safe UUID", () => {
    assert.equal(resolveRequestId("req_abc-123.ok"), "req_abc-123.ok");
    const generated = resolveRequestId("invalid header with spaces\n");
    assert.match(generated, /^[0-9a-f-]{36}$/);
  });

  it("builds structured log entries with expected severity and without sensitive fields", () => {
    const okEntry = buildRequestLogEntry({
      requestId: "req-1",
      method: "get",
      originalUrl: "/api/questions?token=secret",
      status: 200,
      durationMs: 12.345,
      timestamp: "2026-12-26T18:00:00.000Z",
    });
    assert.equal(okEntry.level, "info");
    assert.equal(okEntry.path, "/api/questions");
    assert.equal(okEntry.durationMs, 12.3);
    assert.equal("ip" in okEntry, false);
    assert.equal("cookies" in okEntry, false);
    assert.equal("authorization" in okEntry, false);

    assert.equal(
      buildRequestLogEntry({
        requestId: "req-2",
        method: "POST",
        originalUrl: "/api/admin/questions",
        status: 403,
        durationMs: 2,
      }).level,
      "warn"
    );

    assert.equal(
      buildRequestLogEntry({
        requestId: "req-3",
        method: "GET",
        originalUrl: "/api/questions",
        status: 500,
        durationMs: 5,
      }).level,
      "error"
    );
  });
});
