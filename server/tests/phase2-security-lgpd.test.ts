import assert from "node:assert/strict";
import type { AddressInfo } from "node:net";
import { after, before, beforeEach, describe, it } from "node:test";
import bcrypt from "bcryptjs";
import jwt from "jsonwebtoken";
import mongoose from "mongoose";

const TEST_JWT_SECRET = "test-jwt-secret-preparolimpia-phase2-0123456789";
process.env.NODE_ENV = "test";
process.env.MONGODB_URI = "";
process.env.JWT_SECRET = TEST_JWT_SECRET;
process.env.CLIENT_ORIGIN = "http://localhost:5173";
process.env.TURNSTILE_SECRET_KEY = "";
process.env.LOG_REQUESTS = "false";
process.env.CLOUDINARY_CLOUD_NAME = "demo-cloud";
process.env.CLOUDINARY_API_KEY = "demo-key";
process.env.CLOUDINARY_API_SECRET = "demo-secret";

const { app } = await import("../src/app.js");
const { User } = await import("../src/models/User.js");
const { SimuladoAttempt } = await import("../src/models/SimuladoAttempt.js");
const { ExamQuestionTag } = await import("../src/models/ExamQuestionTag.js");

const STUDENT_ID = "507f1f77bcf86cd799439031";
const ADMIN_ID = "507f1f77bcf86cd799439032";
const TAG_ID = "507f1f77bcf86cd799439033";
const ATTEMPT_ID = "507f1f77bcf86cd799439034";

function makeToken(payload: {
  sub: string;
  email: string;
  role: "student" | "admin";
  tv: number;
}) {
  return jwt.sign(payload, TEST_JWT_SECRET, { algorithm: "HS256", expiresIn: "1h" });
}

const studentToken = makeToken({
  sub: STUDENT_ID,
  email: "aluna@exemplo.com",
  role: "student",
  tv: 0,
});

const adminToken = makeToken({
  sub: ADMIN_ID,
  email: "admin@exemplo.com",
  role: "admin",
  tv: 0,
});

interface MockUserRecord {
  _id: string;
  name: string;
  nickname: string;
  email: string;
  passwordHash: string;
  role: "student" | "admin";
  tokenVersion: number;
  emailVerified: boolean;
  failedLoginAttempts: number;
  lockUntil: Date | null;
  createdAt: Date;
  updatedAt: Date;
  completedChecklistKeys: string[];
  questionProgress: Array<{
    questionId: string;
    selectedOption?: string;
    correct: boolean;
    selfAssessed: boolean;
    answeredAt: Date;
  }>;
  videoProgress: Array<{
    videoId: string;
    watched: boolean;
    saved: boolean;
    updatedAt: Date;
  }>;
  trackProgress: Array<{
    trackId: string;
    status: "active" | "paused" | "completed";
    completedStepIds: string[];
    startedAt: Date;
    updatedAt: Date;
    lastActivityAt: Date | null;
  }>;
  studyGoals: {
    weeklyQuestionsTarget: number;
    weeklyVideosTarget: number;
    weeklyModulesTarget: number;
    timezone: string;
  };
  studyActivityDates: string[];
  save: () => Promise<MockUserRecord>;
}

let baseUrl = "";
let server: ReturnType<typeof app.listen>;
let passwordHashFixture = "";

const originalReadyStateDesc = Object.getOwnPropertyDescriptor(
  mongoose.connection,
  "readyState"
);

const originals = {
  userFindOne: User.findOne,
  userFindById: User.findById,
  userCreate: User.create,
  userFindByIdAndUpdate: User.findByIdAndUpdate,
  userDeleteOne: User.deleteOne,
  attemptFind: SimuladoAttempt.find,
  attemptDeleteMany: SimuladoAttempt.deleteMany,
  examTagCreate: ExamQuestionTag.create,
  examTagFindByIdAndUpdate: ExamQuestionTag.findByIdAndUpdate,
};

let usersById = new Map<string, MockUserRecord>();
let deletedUserFilter: Record<string, unknown> | null = null;
let deletedAttemptsFilter: Record<string, unknown> | null = null;
let deleteOrder: string[] = [];
let lastCreatedExamTag: Record<string, unknown> | null = null;
let lastUpdatedExamTag: Record<string, unknown> | null = null;

function mockQuery<T>(result: T) {
  const query = {
    select() {
      return query;
    },
    sort() {
      return query;
    },
    limit() {
      return query;
    },
    async lean() {
      return result;
    },
    then(resolve: (val: T) => void, reject?: (err: unknown) => void) {
      return Promise.resolve(result).then(resolve, reject);
    },
  };
  return query;
}

function makeMockUser(overrides: Partial<MockUserRecord> = {}): MockUserRecord {
  const record: MockUserRecord = {
    _id: STUDENT_ID,
    name: "Ana Olímpica",
    nickname: "ana_math",
    email: "aluna@exemplo.com",
    passwordHash: passwordHashFixture,
    role: "student",
    tokenVersion: 0,
    emailVerified: false,
    failedLoginAttempts: 0,
    lockUntil: null,
    createdAt: new Date("2026-01-10T10:00:00.000Z"),
    updatedAt: new Date("2026-02-10T10:00:00.000Z"),
    completedChecklistKeys: ["obmep:1"],
    questionProgress: [
      {
        questionId: "q-100",
        selectedOption: "B",
        correct: true,
        selfAssessed: false,
        answeredAt: new Date("2026-02-01T12:00:00.000Z"),
      },
    ],
    videoProgress: [],
    trackProgress: [],
    studyGoals: {
      weeklyQuestionsTarget: 10,
      weeklyVideosTarget: 3,
      weeklyModulesTarget: 1,
      timezone: "America/Sao_Paulo",
    },
    studyActivityDates: ["2026-02-01"],
    async save() {
      usersById.set(record._id, record);
      return record;
    },
    ...overrides,
  };
  return record;
}

before(async () => {
  passwordHashFixture = await bcrypt.hash("SenhaForte123", 4);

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
    findOne: originals.userFindOne,
    findById: originals.userFindById,
    create: originals.userCreate,
    findByIdAndUpdate: originals.userFindByIdAndUpdate,
    deleteOne: originals.userDeleteOne,
  });
  Object.assign(SimuladoAttempt, {
    find: originals.attemptFind,
    deleteMany: originals.attemptDeleteMany,
  });
  Object.assign(ExamQuestionTag, {
    create: originals.examTagCreate,
    findByIdAndUpdate: originals.examTagFindByIdAndUpdate,
  });

  if (originalReadyStateDesc) {
    Object.defineProperty(mongoose.connection, "readyState", originalReadyStateDesc);
  }

  server.closeAllConnections?.();
  await new Promise<void>((resolve, reject) => {
    server.close((err) => (err ? reject(err) : resolve()));
  });
});

beforeEach(() => {
  usersById = new Map([
    [STUDENT_ID, makeMockUser()],
    [
      ADMIN_ID,
      makeMockUser({
        _id: ADMIN_ID,
        name: "Admin",
        nickname: "admin",
        email: "admin@exemplo.com",
        role: "admin",
      }),
    ],
  ]);
  deletedUserFilter = null;
  deletedAttemptsFilter = null;
  deleteOrder = [];
  lastCreatedExamTag = null;
  lastUpdatedExamTag = null;

  User.findOne = ((filter: { email?: string }) => {
    const found = Array.from(usersById.values()).find(
      (u) => u.email === filter.email
    );
    return mockQuery(found || null);
  }) as unknown as typeof User.findOne;

  User.findById = ((id: string) => {
    const found = usersById.get(String(id)) || null;
    return mockQuery(found);
  }) as unknown as typeof User.findById;

  User.create = (async (doc: Record<string, unknown>) => {
    const created = makeMockUser({
      _id: "507f1f77bcf86cd799439099",
      name: String(doc.name || ""),
      nickname: String(doc.nickname || ""),
      email: String(doc.email || ""),
      passwordHash: String(doc.passwordHash || ""),
      role: "student",
      tokenVersion: 0,
      completedChecklistKeys: [],
      questionProgress: [],
    });
    usersById.set(created._id, created);
    return created;
  }) as unknown as typeof User.create;

  User.findByIdAndUpdate = ((id: string, update: Record<string, unknown>) => {
    const target = usersById.get(String(id));
    if (!target) return mockQuery(null);
    if (update.$inc && typeof (update.$inc as { tokenVersion?: number }).tokenVersion === "number") {
      target.tokenVersion += (update.$inc as { tokenVersion: number }).tokenVersion;
    }
    if (update.$set && typeof update.$set === "object") {
      Object.assign(target, update.$set);
    }
    if (Array.isArray(update.completedChecklistKeys)) {
      target.completedChecklistKeys = update.completedChecklistKeys as string[];
    }
    return mockQuery(target);
  }) as unknown as typeof User.findByIdAndUpdate;

  User.deleteOne = (async (filter: Record<string, unknown>) => {
    deletedUserFilter = filter;
    deleteOrder.push("User.deleteOne");
    usersById.delete(String(filter._id));
    return { deletedCount: 1 };
  }) as unknown as typeof User.deleteOne;

  SimuladoAttempt.find = (() =>
    mockQuery([
      {
        _id: ATTEMPT_ID,
        userId: STUDENT_ID,
        title: "Simulado OBMEP Nível 2",
        olympiad: "obmep",
        level: "Nível 2",
        difficulty: "medio",
        questionIds: ["q1", "q2"],
        answers: [
          {
            questionId: "q1",
            selectedOption: "A",
            correct: true,
            topic: "algebra",
            difficulty: "facil",
          },
          {
            questionId: "q2",
            selectedOption: "C",
            correct: false,
            topic: "geometria",
            difficulty: "medio",
          },
        ],
        totalQuestions: 2,
        correctCount: 1,
        accuracyPercent: 50,
        timerEnabled: true,
        timeLimitSeconds: 1200,
        elapsedSeconds: 420,
        byTopic: [
          { topic: "algebra", total: 1, correct: 1, accuracyPercent: 100 },
          { topic: "geometria", total: 1, correct: 0, accuracyPercent: 0 },
        ],
        byDifficulty: [
          { difficulty: "facil", total: 1, correct: 1, accuracyPercent: 100 },
          { difficulty: "medio", total: 1, correct: 0, accuracyPercent: 0 },
        ],
        completedAt: new Date("2026-02-15T15:00:00.000Z"),
        createdAt: new Date("2026-02-15T15:00:00.000Z"),
      },
    ])) as unknown as typeof SimuladoAttempt.find;

  SimuladoAttempt.deleteMany = (async (filter: Record<string, unknown>) => {
    deletedAttemptsFilter = filter;
    deleteOrder.push("SimuladoAttempt.deleteMany");
    return { deletedCount: 1 };
  }) as unknown as typeof SimuladoAttempt.deleteMany;

  ExamQuestionTag.create = (async (doc: Record<string, unknown>) => {
    lastCreatedExamTag = doc;
    return { _id: TAG_ID, ...doc };
  }) as unknown as typeof ExamQuestionTag.create;

  ExamQuestionTag.findByIdAndUpdate = ((_id: string, payload: Record<string, unknown>) => {
    lastUpdatedExamTag = payload;
    return mockQuery({ _id: TAG_ID, ...payload });
  }) as unknown as typeof ExamQuestionTag.findByIdAndUpdate;
});

async function api(path: string, init?: RequestInit) {
  return fetch(`${baseUrl}${path}`, init);
}

describe("Fase 2 — Fluxos críticos de Auth, Lockout e Rate Limit", () => {
  it("POST /api/auth/register cria conta sanitizada e rejeita duplicata ou senha fraca", async () => {
    const weak = await api("/api/auth/register", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        name: "Novo Estudante",
        email: "novo@exemplo.com",
        password: "fraca",
      }),
    });
    assert.equal(weak.status, 400);

    const created = await api("/api/auth/register", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        name: "<b>Carlos</b> <script>alert(1)</script>Silva",
        nickname: "carlos_obm",
        email: "CARLOS@EXEMPLO.COM",
        password: "SenhaForte123",
      }),
    });
    assert.equal(created.status, 201);
    assert.equal(created.headers.get("cache-control"), "no-store");
    const cookieHeader = created.headers.get("set-cookie") || "";
    assert.match(cookieHeader, /preparolimpia_session=/);
    assert.match(cookieHeader, /HttpOnly/i);
    const body = (await created.json()) as { user: { name: string; email: string } };
    assert.equal(body.user.name, "Carlos Silva");
    assert.equal(body.user.email, "carlos@exemplo.com");

    const duplicate = await api("/api/auth/register", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        name: "Duplicado",
        email: "aluna@exemplo.com",
        password: "SenhaForte123",
      }),
    });
    assert.equal(duplicate.status, 409);
  });

  it("POST /api/auth/login valida credenciais, aplica lockout progressivo e logout revoga tokenVersion", async () => {
    // 5 tentativas incorretas disparam lockout
    for (let i = 0; i < 5; i += 1) {
      const fail = await api("/api/auth/login", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          email: "aluna@exemplo.com",
          password: "SenhaErrada999",
        }),
      });
      assert.equal(fail.status, 401);
    }

    const user = usersById.get(STUDENT_ID)!;
    assert.ok(user.lockUntil && user.lockUntil.getTime() > Date.now());

    // Mesmo com senha correta durante lockout, retorna 401 genérico
    const lockedAttempt = await api("/api/auth/login", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        email: "aluna@exemplo.com",
        password: "SenhaForte123",
      }),
    });
    assert.equal(lockedAttempt.status, 401);

    // Libera lockout e realiza login válido
    user.lockUntil = null;
    user.failedLoginAttempts = 0;

    const okLogin = await api("/api/auth/login", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        email: "aluna@exemplo.com",
        password: "SenhaForte123",
      }),
    });
    assert.equal(okLogin.status, 200);

    // Logout revoga tokenVersion
    const logoutRes = await api("/api/auth/logout", {
      method: "POST",
      headers: { Authorization: `Bearer ${studentToken}` },
    });
    assert.equal(logoutRes.status, 200);
    assert.equal(usersById.get(STUDENT_ID)?.tokenVersion, 1);
  });

  it("PUT /api/auth/me/checklist aplica apiWriteLimiter e devolve headers de rate limit + no-store", async () => {
    const res = await api("/api/auth/me/checklist", {
      method: "PUT",
      headers: {
        Authorization: `Bearer ${studentToken}`,
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ keys: ["obmep:1", "oba:2"] }),
    });
    assert.equal(res.status, 200);
    assert.equal(res.headers.get("cache-control"), "no-store");
    assert.ok(
      res.headers.get("ratelimit") || res.headers.get("ratelimit-policy"),
      "Esperado cabeçalho padrão de rate limit em PUT /api/auth/me/checklist"
    );
  });
});

describe("Fase 2 — LGPD completa (export e exclusão com SimuladoAttempt)", () => {
  it("GET /api/auth/me/export inclui histórico de SimuladoAttempt e resumo atualizado", async () => {
    const res = await api("/api/auth/me/export", {
      headers: { Authorization: `Bearer ${studentToken}` },
    });
    assert.equal(res.status, 200);
    assert.equal(res.headers.get("cache-control"), "no-store");
    assert.match(res.headers.get("content-disposition") || "", /attachment;/i);

    const exported = (await res.json()) as {
      platform: string;
      summary: { simuladoAttemptsCount: number; totalAnswered: number };
      simuladoAttempts: Array<{
        id: string;
        title: string;
        olympiad: string;
        accuracyPercent: number;
      }>;
    };

    assert.equal(exported.platform, "PreparOlímpia");
    assert.equal(exported.summary.totalAnswered, 1);
    assert.equal(exported.summary.simuladoAttemptsCount, 1);
    assert.equal(exported.simuladoAttempts.length, 1);
    assert.equal(exported.simuladoAttempts[0].id, ATTEMPT_ID);
    assert.equal(exported.simuladoAttempts[0].title, "Simulado OBMEP Nível 2");
    assert.equal(exported.simuladoAttempts[0].accuracyPercent, 50);
  });

  it("DELETE /api/auth/me apaga todos os SimuladoAttempt do usuário antes de apagar a conta", async () => {
    const lgpdHeaders = {
      Authorization: `Bearer ${studentToken}`,
      "Content-Type": "application/json",
      "X-Forwarded-For": "198.51.100.42",
    };
    const wrongConfirm = await api("/api/auth/me", {
      method: "DELETE",
      headers: lgpdHeaders,
      body: JSON.stringify({
        password: "SenhaForte123",
        confirmation: "excluir",
      }),
    });
    assert.equal(wrongConfirm.status, 400);
    assert.equal(deletedAttemptsFilter, null);

    const wrongPass = await api("/api/auth/me", {
      method: "DELETE",
      headers: lgpdHeaders,
      body: JSON.stringify({
        password: "SenhaIncorreta999",
        confirmation: "EXCLUIR",
      }),
    });
    assert.equal(wrongPass.status, 401);
    assert.equal(deletedAttemptsFilter, null);

    const deleted = await api("/api/auth/me", {
      method: "DELETE",
      headers: lgpdHeaders,
      body: JSON.stringify({
        password: "SenhaForte123",
        confirmation: "EXCLUIR",
      }),
    });
    assert.equal(deleted.status, 200);
    assert.deepEqual(deletedAttemptsFilter, { userId: STUDENT_ID });
    assert.deepEqual(deletedUserFilter, { _id: STUDENT_ID });
    assert.deepEqual(deleteOrder, ["SimuladoAttempt.deleteMany", "User.deleteOne"]);
  });
});

describe("Fase 2 — Segurança: CSRF protocolo, Cloudinary upload e sanitização em /api/exam-questions", () => {
  it("CSRF valida protocolo (http: vs https:) além do host", async () => {
    const host = new URL(baseUrl).host;

    // Requisição marcada como https pelo proxy, mas Origin em http:// -> 403
    const downgradedOrigin = await api("/api/auth/me/checklist", {
      method: "PUT",
      headers: {
        Origin: `http://${host}`,
        "X-Forwarded-Proto": "https",
        Authorization: `Bearer ${studentToken}`,
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ keys: ["obmep:1"] }),
    });
    assert.equal(downgradedOrigin.status, 403);

    // Requisição local http://, mas Origin em https:// -> 403
    const mismatchedHttpsOrigin = await api("/api/auth/me/checklist", {
      method: "PUT",
      headers: {
        Origin: `https://${host}`,
        Authorization: `Bearer ${studentToken}`,
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ keys: ["obmep:1"] }),
    });
    assert.equal(mismatchedHttpsOrigin.status, 403);

    // Protocolo + host idênticos -> 200
    const matchingOrigin = await api("/api/auth/me/checklist", {
      method: "PUT",
      headers: {
        Origin: `http://${host}`,
        Authorization: `Bearer ${studentToken}`,
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ keys: ["obmep:1"] }),
    });
    assert.equal(matchingOrigin.status, 200);
  });

  it("POST /api/admin/questions/upload-image bloqueia SVG e PNG com magic bytes inválidos", async () => {
    const headers = {
      Authorization: `Bearer ${adminToken}`,
      "Content-Type": "application/json",
    };

    const svgRes = await api("/api/admin/questions/upload-image", {
      method: "POST",
      headers,
      body: JSON.stringify({
        dataUri: `data:image/svg+xml;base64,${Buffer.from("<svg><script>alert(1)</script></svg>").toString("base64")}`,
        name: "figura-maliciosa",
      }),
    });
    assert.equal(svgRes.status, 400);

    const fakePngRes = await api("/api/admin/questions/upload-image", {
      method: "POST",
      headers,
      body: JSON.stringify({
        dataUri: `data:image/png;base64,${Buffer.from("isto nao e um arquivo png valido").toString("base64")}`,
        name: "png-falso",
      }),
    });
    assert.equal(fakePngRes.status, 400);
  });

  it("POST e PATCH /api/exam-questions aplicam sanitizeText em título, resumo, fase, nível e subtópicos", async () => {
    const headers = {
      Authorization: `Bearer ${adminToken}`,
      "Content-Type": "application/json",
    };

    const createdRes = await api("/api/exam-questions", {
      method: "POST",
      headers,
      body: JSON.stringify({
        area: "matematica",
        olympiad: "obmep",
        year: 2025,
        phase: "<b>1ª Fase</b>",
        level: "Nível 1 <script>alert(1)</script>",
        questionNumber: 7,
        title: "Divisibilidade <img src=x onerror=alert(1)> por 9",
        summary: "<script>steal()</script>Resumo limpo da questão",
        topic: "teoria-dos-numeros",
        subtopics: ["<i>múltiplos</i>", "<script>bad()</script>"],
        difficulty: "medio",
        examPdfUrl: "https://www.obmep.org.br/provas/2025.pdf",
      }),
    });
    assert.equal(createdRes.status, 201);
    assert.equal(lastCreatedExamTag?.title, "Divisibilidade por 9");
    assert.equal(lastCreatedExamTag?.summary, "Resumo limpo da questão");
    assert.equal(lastCreatedExamTag?.phase, "1ª Fase");
    assert.equal(lastCreatedExamTag?.level, "Nível 1");
    assert.deepEqual(lastCreatedExamTag?.subtopics, ["múltiplos"]);

    const patchRes = await api(`/api/exam-questions/${TAG_ID}`, {
      method: "PATCH",
      headers,
      body: JSON.stringify({
        title: "<svg onload=1></svg>Contagem <script>x()</script>combinatória",
        summary: "javascript:alert(1) Texto atualizado",
        subtopics: ["<b>princípio multiplicativo</b>"],
      }),
    });
    assert.equal(patchRes.status, 200);
    assert.equal(lastUpdatedExamTag?.title, "Contagem combinatória");
    assert.equal(lastUpdatedExamTag?.summary, "alert(1) Texto atualizado");
    assert.deepEqual(lastUpdatedExamTag?.subtopics, ["princípio multiplicativo"]);
  });
});
