import assert from "node:assert/strict";
import type { AddressInfo } from "node:net";
import { after, before, beforeEach, describe, it } from "node:test";
import jwt from "jsonwebtoken";
import mongoose from "mongoose";

const TEST_JWT_SECRET = "test-jwt-secret-preparolimpia-etapa5-0123456789";
process.env.NODE_ENV = "test";
process.env.MONGODB_URI = "";
process.env.JWT_SECRET = TEST_JWT_SECRET;
process.env.CLIENT_ORIGIN = "http://localhost:5173";
process.env.TURNSTILE_SECRET_KEY = "";
process.env.LOG_REQUESTS = "false";

const { app } = await import("../src/app.js");
const { User } = await import("../src/models/User.js");
const { Question } = await import("../src/models/Question.js");
const { VideoLesson } = await import("../src/models/VideoLesson.js");
const { SimuladoAttempt } = await import("../src/models/SimuladoAttempt.js");
const {
  createVideoLessonSchema,
  getDurationFilterClause,
  videoProgressSchema,
} = await import("../src/lib/videoSchemas.js");
const {
  computeSimuladoBreakdown,
  submitSimuladoAttemptSchema,
} = await import("../src/lib/simuladoSchemas.js");
const { VIDEO_LESSONS_SEED } = await import("../src/data/videoLessonsSeed.js");

const STUDENT_ID = "507f1f77bcf86cd799439011";
const Q1_ID = "507f1f77bcf86cd799439101";
const Q2_ID = "507f1f77bcf86cd799439102";
const VIDEO_ID = "507f1f77bcf86cd799439201";
const ATTEMPT_ID = "507f1f77bcf86cd799439301";

const studentToken = jwt.sign(
  { sub: STUDENT_ID, email: "estudante@exemplo.com", role: "student", tv: 0 },
  TEST_JWT_SECRET,
  { algorithm: "HS256", expiresIn: "1h" }
);

let baseUrl = "";
let server: ReturnType<typeof app.listen>;

const originalReadyStateDesc = Object.getOwnPropertyDescriptor(
  mongoose.connection,
  "readyState"
);

const originals = {
  userFindById: User.findById,
  userFindByIdAndUpdate: User.findByIdAndUpdate,
  questionFind: Question.find,
  videoFind: VideoLesson.find,
  videoCountDocuments: VideoLesson.countDocuments,
  videoDistinct: VideoLesson.distinct,
  videoFindOne: VideoLesson.findOne,
  attemptFind: SimuladoAttempt.find,
  attemptCreate: SimuladoAttempt.create,
  attemptFindOneAndDelete: SimuladoAttempt.findOneAndDelete,
};

let lastVideoFilter: Record<string, unknown> | null = null;
let lastQuestionSelect: string | null = null;
let lastUserUpdate: Record<string, unknown> | null = null;
let lastAttemptCreated: Record<string, unknown> | null = null;
let lastAttemptDeleteQuery: Record<string, unknown> | null = null;

function mockQuery<T>(result: T, onSelect?: (projection: string) => void) {
  const query = {
    select(projection: string) {
      if (onSelect) onSelect(projection);
      return query;
    },
    sort() {
      return query;
    },
    skip() {
      return query;
    },
    limit() {
      return query;
    },
    async lean() {
      return result;
    },
  };
  return query;
}

before(async () => {
  Object.defineProperty(mongoose.connection, "readyState", {
    configurable: true,
    get: () => 1,
  });

  await new Promise<void>((resolve) => {
    server = app.listen(0, "127.0.0.1", () => {
      const address = server.address() as AddressInfo;
      baseUrl = `http://127.0.0.1:${address.port}`;
      resolve();
    });
  });
});

after(async () => {
  Object.assign(User, {
    findById: originals.userFindById,
    findByIdAndUpdate: originals.userFindByIdAndUpdate,
  });
  Object.assign(Question, { find: originals.questionFind });
  Object.assign(VideoLesson, {
    find: originals.videoFind,
    countDocuments: originals.videoCountDocuments,
    distinct: originals.videoDistinct,
    findOne: originals.videoFindOne,
  });
  Object.assign(SimuladoAttempt, {
    find: originals.attemptFind,
    create: originals.attemptCreate,
    findOneAndDelete: originals.attemptFindOneAndDelete,
  });

  if (originalReadyStateDesc) {
    Object.defineProperty(mongoose.connection, "readyState", originalReadyStateDesc);
  }

  await new Promise<void>((resolve, reject) => {
    server.close((err) => (err ? reject(err) : resolve()));
  });
});

beforeEach(() => {
  lastVideoFilter = null;
  lastQuestionSelect = null;
  lastUserUpdate = null;
  lastAttemptCreated = null;
  lastAttemptDeleteQuery = null;

  User.findById = ((id: string) =>
    mockQuery(
      id === STUDENT_ID
        ? {
            _id: STUDENT_ID,
            email: "estudante@exemplo.com",
            role: "student",
            tokenVersion: 0,
          }
        : null
    )) as unknown as typeof User.findById;

  User.findByIdAndUpdate = ((_id: string, update: Record<string, unknown>) => {
    lastUserUpdate = update;
    return mockQuery({
      _id: STUDENT_ID,
      videoProgress: (update.videoProgress as unknown[]) || [],
    });
  }) as unknown as typeof User.findByIdAndUpdate;

  VideoLesson.find = ((filter: Record<string, unknown>) => {
    lastVideoFilter = filter;
    return mockQuery([
      {
        _id: VIDEO_ID,
        title: "Equações e produtos notáveis",
        description: "Aula gratuita",
        url: "https://portaldaobmep.impa.br/",
        platform: "portal-obmep",
        author: "Portal da OBMEP — IMPA",
        area: "matematica",
        topic: "algebra",
        olympiads: ["obmep"],
        difficulty: "facil",
        format: "curso",
        durationMinutes: 180,
        published: true,
      },
    ]);
  }) as unknown as typeof VideoLesson.find;
  VideoLesson.countDocuments = (async () => 1) as unknown as typeof VideoLesson.countDocuments;
  VideoLesson.distinct = (async (field: string) => {
    if (field === "topic") return ["algebra", "geometria"];
    if (field === "platform") return ["portal-obmep", "youtube"];
    if (field === "format") return ["aula", "curso"];
    if (field === "difficulty") return ["facil", "medio"];
    if (field === "area") return ["matematica"];
    if (field === "olympiads") return ["obmep", "canguru"];
    return [];
  }) as unknown as typeof VideoLesson.distinct;
  VideoLesson.findOne = (() =>
    mockQuery({ _id: VIDEO_ID, title: "Equações e produtos notáveis" })) as unknown as typeof VideoLesson.findOne;

  Question.find = (() =>
    mockQuery(
      [
        {
          _id: Q1_ID,
          title: "Questão 1",
          statement: "Quanto é $2+2$?",
          olympiad: "obmep",
          level: "Nível 1",
          topic: "algebra",
          difficulty: "facil",
          type: "multipla_escolha",
          options: [
            { label: "A", text: "3" },
            { label: "B", text: "4" },
          ],
          correctOption: "B",
          hint: "Some dois pares.",
          authorSolution: "Temos $2 + 2 = 4$.",
          published: true,
          deletedAt: null,
        },
        {
          _id: Q2_ID,
          title: "Questão 2",
          statement: "Área do quadrado de lado $3$.",
          olympiad: "canguru",
          level: "Nível 1",
          topic: "geometria",
          difficulty: "dificil",
          type: "multipla_escolha",
          options: [
            { label: "A", text: "6" },
            { label: "B", text: "9" },
          ],
          correctOption: "B",
          hint: "Eleve o lado ao quadrado.",
          authorSolution: "A área é $3^2 = 9$.",
          published: true,
          deletedAt: null,
        },
      ],
      (projection) => {
        lastQuestionSelect = projection;
      }
    )) as unknown as typeof Question.find;

  SimuladoAttempt.find = (() => mockQuery([])) as unknown as typeof SimuladoAttempt.find;
  SimuladoAttempt.create = (async (doc: Record<string, unknown>) => {
    lastAttemptCreated = doc;
    return { _id: ATTEMPT_ID, ...doc };
  }) as unknown as typeof SimuladoAttempt.create;
  SimuladoAttempt.findOneAndDelete = ((query: Record<string, unknown>) => {
    lastAttemptDeleteQuery = query;
    return mockQuery({ _id: ATTEMPT_ID });
  }) as unknown as typeof SimuladoAttempt.findOneAndDelete;
});

describe("Schemas e seed de Videoaulas (Etapa 5)", () => {
  it("valida todos os itens do seed videoLessons.json", () => {
    assert.ok(VIDEO_LESSONS_SEED.length >= 12);
    for (const item of VIDEO_LESSONS_SEED) {
      const parsed = createVideoLessonSchema.safeParse(item);
      assert.equal(
        parsed.success,
        true,
        `Seed inválido em "${item.title}": ${parsed.success ? "" : parsed.error.issues[0]?.message}`
      );
    }
  });

  it("rejeita URL sem HTTPS no schema de videoaula", () => {
    const parsed = createVideoLessonSchema.safeParse({
      title: "Aula insegura",
      url: "http://exemplo.com/aula",
      platform: "youtube",
      author: "Canal Teste",
      topic: "algebra",
      durationMinutes: 15,
    });
    assert.equal(parsed.success, false);
  });

  it("calcula faixas de duração corretamente", () => {
    assert.deepEqual(getDurationFilterClause("curta"), { $lte: 15 });
    assert.deepEqual(getDurationFilterClause("media"), { $gt: 15, $lte: 45 });
    assert.deepEqual(getDurationFilterClause("longa"), { $gt: 45 });
  });

  it("valida videoProgressSchema e rejeita ID malicioso", () => {
    assert.equal(
      videoProgressSchema.safeParse({
        entries: [{ videoId: VIDEO_ID, watched: true, saved: false }],
      }).success,
      true
    );
    assert.equal(
      videoProgressSchema.safeParse({
        entries: [{ videoId: "../hack", watched: true, saved: false }],
      }).success,
      false
    );
  });
});

describe("Schemas e cálculo de Simulados (Etapa 5)", () => {
  it("valida payload de envio e rejeita ID inválido", () => {
    const ok = submitSimuladoAttemptSchema.safeParse({
      title: "Simulado OBMEP",
      olympiad: "obmep",
      questionIds: [Q1_ID, Q2_ID],
      answers: [
        { questionId: Q1_ID, selectedOption: "B" },
        { questionId: Q2_ID, selectedOption: "A" },
      ],
      timerEnabled: true,
      timeLimitSeconds: 1200,
      elapsedSeconds: 300,
    });
    assert.equal(ok.success, true);

    const bad = submitSimuladoAttemptSchema.safeParse({
      title: "Simulado Inválido",
      olympiad: "obmep",
      questionIds: ["nao-object-id"],
      answers: [],
    });
    assert.equal(bad.success, false);
  });

  it("aceita oba e rejeita obafog no schema de simulado", () => {
    const obaOk = submitSimuladoAttemptSchema.safeParse({
      title: "Simulado OBA",
      olympiad: "oba",
      questionIds: [Q1_ID],
      answers: [{ questionId: Q1_ID, selectedOption: "B" }],
    });
    assert.equal(obaOk.success, true);

    const obafogBad = submitSimuladoAttemptSchema.safeParse({
      title: "Simulado OBAFOG",
      olympiad: "obafog",
      questionIds: [Q1_ID],
      answers: [{ questionId: Q1_ID, selectedOption: "B" }],
    });
    assert.equal(obafogBad.success, false);
  });

  it("computa breakdown por tema e dificuldade corretamente", () => {
    const breakdown = computeSimuladoBreakdown([
      {
        questionId: Q1_ID,
        selectedOption: "B",
        correct: true,
        topic: "algebra",
        difficulty: "facil",
      },
      {
        questionId: Q2_ID,
        selectedOption: "A",
        correct: false,
        topic: "geometria",
        difficulty: "dificil",
      },
    ]);
    assert.equal(breakdown.totalQuestions, 2);
    assert.equal(breakdown.correctCount, 1);
    assert.equal(breakdown.accuracyPercent, 50);
    assert.equal(breakdown.byTopic.length, 2);
    assert.equal(breakdown.byDifficulty.length, 2);
    assert.deepEqual(breakdown.byTopic[0], {
      topic: "algebra",
      total: 1,
      correct: 1,
      accuracyPercent: 100,
    });
  });
});

describe("Rotas HTTP /api/videos, /api/auth/me/videos e /api/simulados", () => {
  it("aplica filtros de conteúdo, dificuldade, plataforma, formato e duração em GET /api/videos", async () => {
    const res = await fetch(
      `${baseUrl}/api/videos?topic=algebra&difficulty=facil&platform=portal-obmep&format=curso&duration=longa`
    );
    assert.equal(res.status, 200);
    const data = (await res.json()) as { items: unknown[]; total: number };
    assert.equal(data.total, 1);
    assert.equal(lastVideoFilter?.topic, "algebra");
    assert.equal(lastVideoFilter?.difficulty, "facil");
    assert.equal(lastVideoFilter?.platform, "portal-obmep");
    assert.equal(lastVideoFilter?.format, "curso");
    assert.deepEqual(lastVideoFilter?.durationMinutes, { $gt: 45 });
  });

  it("rejeita filtros inválidos em GET /api/videos", async () => {
    const badPlatform = await fetch(`${baseUrl}/api/videos?platform=tiktok`);
    assert.equal(badPlatform.status, 400);

    const badDuration = await fetch(`${baseUrl}/api/videos?duration=eterna`);
    assert.equal(badDuration.status, 400);
  });

  it("persiste videoaulas assistidas/salvas em PUT /api/auth/me/videos e remove vazias", async () => {
    const unauth = await fetch(`${baseUrl}/api/auth/me/videos`, {
      method: "PUT",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ entries: [] }),
    });
    assert.equal(unauth.status, 401);

    const res = await fetch(`${baseUrl}/api/auth/me/videos`, {
      method: "PUT",
      headers: {
        "Content-Type": "application/json",
        Authorization: `Bearer ${studentToken}`,
      },
      body: JSON.stringify({
        entries: [
          { videoId: VIDEO_ID, watched: true, saved: true },
          { videoId: "507f1f77bcf86cd799439299", watched: false, saved: false },
        ],
      }),
    });
    assert.equal(res.status, 200);
    const saved = (lastUserUpdate?.videoProgress as Array<{ videoId: string }>) || [];
    assert.equal(saved.length, 1);
    assert.equal(saved[0].videoId, VIDEO_ID);
  });

  it("monta simulado em GET /api/simulados/questions sem expor gabarito, dica ou solução", async () => {
    const res = await fetch(`${baseUrl}/api/simulados/questions?olympiad=misto&count=2`);
    assert.equal(res.status, 200);
    const body = (await res.json()) as {
      items: Array<Record<string, unknown>>;
      totalAvailable: number;
    };
    assert.equal(body.items.length, 2);
    assert.equal(body.totalAvailable, 2);
    assert.equal(lastQuestionSelect, "-correctOption -hint -authorSolution");
    for (const item of body.items) {
      assert.equal("correctOption" in item, false);
      assert.equal("hint" in item, false);
      assert.equal("authorSolution" in item, false);
    }

    const obaRes = await fetch(`${baseUrl}/api/simulados/questions?olympiad=oba&count=2`);
    assert.equal(obaRes.status, 200);

    const obafogRes = await fetch(`${baseUrl}/api/simulados/questions?olympiad=obafog&count=2`);
    assert.equal(obafogRes.status, 400);
  });

  it("corrige simulado visitante em POST /api/simulados/grade e devolve gabarito/solução", async () => {
    const res = await fetch(`${baseUrl}/api/simulados/grade`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        title: "Simulado Visitante",
        olympiad: "oba",
        questionIds: [Q1_ID, Q2_ID],
        answers: [
          { questionId: Q1_ID, selectedOption: "B" },
          { questionId: Q2_ID, selectedOption: "A" },
        ],
      }),
    });
    assert.equal(res.status, 200);
    const body = (await res.json()) as {
      attempt: { correctCount: number; totalQuestions: number; accuracyPercent: number };
      review: Array<{ questionId: string; correctOption: string; hint: string; authorSolution: string }>;
    };
    assert.equal(body.attempt.correctCount, 1);
    assert.equal(body.attempt.totalQuestions, 2);
    assert.equal(body.attempt.accuracyPercent, 50);
    assert.equal(body.review.length, 2);
    assert.equal(body.review[0].correctOption, "B");
    assert.equal(body.review[0].authorSolution, "Temos $2 + 2 = 4$.");
    assert.equal(lastAttemptCreated, null);
  });

  it("exige auth em /api/simulados/attempts e corrige no servidor devolvendo review", async () => {
    const unauth = await fetch(`${baseUrl}/api/simulados/attempts`);
    assert.equal(unauth.status, 401);

    const res = await fetch(`${baseUrl}/api/simulados/attempts`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        Authorization: `Bearer ${studentToken}`,
      },
      body: JSON.stringify({
        title: "Simulado Misto Teste",
        olympiad: "misto",
        questionIds: [Q1_ID, Q2_ID],
        answers: [
          { questionId: Q1_ID, selectedOption: "B" },
          { questionId: Q2_ID, selectedOption: "A" },
        ],
        timerEnabled: true,
        timeLimitSeconds: 600,
        elapsedSeconds: 120,
      }),
    });
    assert.equal(res.status, 201);
    const body = (await res.json()) as {
      attempt: { correctCount: number };
      review: Array<{ questionId: string; correctOption: string; authorSolution: string }>;
    };
    assert.equal(lastAttemptCreated?.userId, STUDENT_ID);
    assert.equal(lastAttemptCreated?.correctCount, 1);
    assert.equal(lastAttemptCreated?.totalQuestions, 2);
    assert.equal(lastAttemptCreated?.accuracyPercent, 50);
    assert.equal(body.review.length, 2);
    assert.equal(body.review[0].correctOption, "B");
    assert.equal(body.review[1].authorSolution, "A área é $3^2 = 9$.");
  });

  it("escopo de exclusão em DELETE /api/simulados/attempts/:id evita IDOR", async () => {
    const res = await fetch(`${baseUrl}/api/simulados/attempts/${ATTEMPT_ID}`, {
      method: "DELETE",
      headers: { Authorization: `Bearer ${studentToken}` },
    });
    assert.equal(res.status, 200);
    assert.deepEqual(lastAttemptDeleteQuery, {
      _id: ATTEMPT_ID,
      userId: STUDENT_ID,
    });
  });
});
