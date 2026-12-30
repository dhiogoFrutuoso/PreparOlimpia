import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";
import type { AddressInfo } from "node:net";
import { after, before, beforeEach, describe, it } from "node:test";
import jwt from "jsonwebtoken";
import mongoose from "mongoose";

const TEST_JWT_SECRET = "test-jwt-secret-preparolimpia-0123456789abcdef";
process.env.NODE_ENV = "test";
process.env.MONGODB_URI = "";
process.env.JWT_SECRET = TEST_JWT_SECRET;
process.env.CLIENT_ORIGIN = "http://localhost:5173";
process.env.TURNSTILE_SECRET_KEY = "";
process.env.LOG_REQUESTS = "false";

const { app } = await import("../src/app.js");
const { User } = await import("../src/models/User.js");
const { Question } = await import("../src/models/Question.js");
const { ExamQuestionTag } = await import("../src/models/ExamQuestionTag.js");
const { ContactMessage } = await import("../src/models/ContactMessage.js");

const STUDENT_ID = "507f1f77bcf86cd799439011";
const ADMIN_ID = "507f1f77bcf86cd799439022";
const VALID_OBJECT_ID = "507f1f77bcf86cd799439099";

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
  email: "estudante@exemplo.com",
  role: "student",
  tv: 0,
});

const adminToken = makeToken({
  sub: ADMIN_ID,
  email: "admin@exemplo.com",
  role: "admin",
  tv: 0,
});

const revokedStudentToken = makeToken({
  sub: STUDENT_ID,
  email: "estudante@exemplo.com",
  role: "student",
  tv: 0,
});

let baseUrl = "";
let server: ReturnType<typeof app.listen>;

const originalReadyStateDesc = Object.getOwnPropertyDescriptor(
  mongoose.connection,
  "readyState"
);

// Stubs restauráveis
const originals = {
  userFindById: User.findById,
  userFindByIdAndUpdate: User.findByIdAndUpdate,
  questionFind: Question.find,
  questionCountDocuments: Question.countDocuments,
  questionDistinct: Question.distinct,
  questionFindOne: Question.findOne,
  questionCreate: Question.create,
  questionFindByIdAndUpdate: Question.findByIdAndUpdate,
  examTagFind: ExamQuestionTag.find,
  examTagAggregate: ExamQuestionTag.aggregate,
  examTagFindOne: ExamQuestionTag.findOne,
  examTagCreate: ExamQuestionTag.create,
  contactCreate: ContactMessage.create,
};

let userTokenVersions = new Map<string, number>([
  [STUDENT_ID, 0],
  [ADMIN_ID, 0],
]);

let lastQuestionFindFilter: Record<string, unknown> | null = null;
let lastQuestionSkip = 0;
let lastQuestionLimit = 0;
let lastExamTagFindFilter: Record<string, unknown> | null = null;
let lastExamTagLimit = 0;
let lastUserUpdate: { id: string; update: Record<string, unknown> } | null = null;
let lastContactCreated: Record<string, unknown> | null = null;
let contactCreateCalls = 0;

function mockQuery<T>(result: T) {
  const query = {
    select() {
      return query;
    },
    sort() {
      return query;
    },
    skip(n: number) {
      lastQuestionSkip = n;
      return query;
    },
    limit(n: number) {
      lastQuestionLimit = n;
      lastExamTagLimit = n;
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
  Object.assign(Question, {
    find: originals.questionFind,
    countDocuments: originals.questionCountDocuments,
    distinct: originals.questionDistinct,
    findOne: originals.questionFindOne,
    create: originals.questionCreate,
    findByIdAndUpdate: originals.questionFindByIdAndUpdate,
  });
  Object.assign(ExamQuestionTag, {
    find: originals.examTagFind,
    aggregate: originals.examTagAggregate,
    findOne: originals.examTagFindOne,
    create: originals.examTagCreate,
  });
  Object.assign(ContactMessage, {
    create: originals.contactCreate,
  });

  if (originalReadyStateDesc) {
    Object.defineProperty(mongoose.connection, "readyState", originalReadyStateDesc);
  }

  await new Promise<void>((resolve, reject) => {
    server.close((err) => (err ? reject(err) : resolve()));
  });
});

beforeEach(() => {
  userTokenVersions = new Map([
    [STUDENT_ID, 0],
    [ADMIN_ID, 0],
  ]);
  lastQuestionFindFilter = null;
  lastQuestionSkip = 0;
  lastQuestionLimit = 0;
  lastExamTagFindFilter = null;
  lastExamTagLimit = 0;
  lastUserUpdate = null;
  lastContactCreated = null;
  contactCreateCalls = 0;

  User.findById = ((id: string) => {
    const role = id === ADMIN_ID ? "admin" : id === STUDENT_ID ? "student" : null;
    if (!role) return mockQuery(null);
    return mockQuery({
      _id: id,
      email: role === "admin" ? "admin@exemplo.com" : "estudante@exemplo.com",
      role,
      tokenVersion: userTokenVersions.get(id) ?? 0,
    });
  }) as unknown as typeof User.findById;

  User.findByIdAndUpdate = ((id: string, update: Record<string, unknown>) => {
    lastUserUpdate = { id: String(id), update };
    return mockQuery({
      _id: id,
      completedChecklistKeys: (update.completedChecklistKeys as string[]) || [],
      questionProgress: (update.questionProgress as unknown[]) || [],
      trackProgress:
        ((update.$set as Record<string, unknown> | undefined)?.trackProgress as unknown[]) || [],
      studyGoals:
        ((update.$set as Record<string, unknown> | undefined)?.studyGoals as Record<string, unknown>) ||
        undefined,
      studyActivityDates:
        ((update.$set as Record<string, unknown> | undefined)?.studyActivityDates as string[]) || [],
    });
  }) as unknown as typeof User.findByIdAndUpdate;

  Question.find = ((filter: Record<string, unknown>) => {
    lastQuestionFindFilter = filter;
    return mockQuery([
      {
        _id: VALID_OBJECT_ID,
        title: "Questão autoral",
        statement: "Se $x < 5$, encontre o maior inteiro.",
        olympiad: "obmep",
        level: "Nível 1",
        topic: "algebra",
        difficulty: "facil",
        published: true,
        deletedAt: null,
      },
    ]);
  }) as unknown as typeof Question.find;

  Question.countDocuments = (async () => 25) as unknown as typeof Question.countDocuments;
  Question.distinct = (async (field: string) => {
    if (field === "olympiad") return ["obmep", "canguru"];
    if (field === "topic") return ["algebra", "geometria"];
    if (field === "level") return ["Nível 1", "Nível 2"];
    if (field === "difficulty") return ["facil", "medio"];
    return [];
  }) as unknown as typeof Question.distinct;
  Question.findOne = (() => mockQuery(null)) as unknown as typeof Question.findOne;
  Question.create = (async (doc: Record<string, unknown>) => ({
    _id: VALID_OBJECT_ID,
    ...doc,
  })) as unknown as typeof Question.create;
  Question.findByIdAndUpdate = ((_id: string, update: Record<string, unknown>) =>
    mockQuery({
      _id: VALID_OBJECT_ID,
      ...((update.$set as Record<string, unknown>) || update),
    })) as unknown as typeof Question.findByIdAndUpdate;

  ExamQuestionTag.find = ((filter: Record<string, unknown>) => {
    lastExamTagFindFilter = filter;
    return mockQuery([
      {
        _id: VALID_OBJECT_ID,
        area: "astronomia",
        olympiad: "oba",
        year: 2024,
        phase: "Fase Única",
        level: "Nível 3",
        questionNumber: 1,
        title: "Fases da Lua",
        topic: "astronomia-base",
        subtopics: ["lua"],
        difficulty: "facil",
        examPdfUrl: "https://site.oba.org.br/prova.pdf",
        published: true,
      },
    ]);
  }) as unknown as typeof ExamQuestionTag.find;

  ExamQuestionTag.aggregate = (async (pipeline: Array<Record<string, unknown>>) => {
    const hasFacet = pipeline.some((stage) => "$facet" in stage);
    if (hasFacet) {
      return [
        {
          areas: [{ _id: "astronomia", count: 1 }],
          olympiads: [{ _id: "oba", count: 1 }],
          years: [{ _id: 2024, count: 1 }],
          levels: [{ _id: "Nível 3", count: 1 }],
          phases: [{ _id: "Fase Única", count: 1 }],
          topics: [{ _id: "astronomia-base", count: 1 }],
          subtopics: [{ _id: "lua", count: 1 }],
          difficulties: [{ _id: "facil", count: 1 }],
          total: [{ count: 1 }],
        },
      ];
    }
    return [{ _id: "astronomia-base", count: 3 }];
  }) as unknown as typeof ExamQuestionTag.aggregate;

  ExamQuestionTag.findOne = (() => mockQuery(null)) as unknown as typeof ExamQuestionTag.findOne;
  ExamQuestionTag.create = (async (doc: Record<string, unknown>) => ({
    _id: VALID_OBJECT_ID,
    ...doc,
  })) as unknown as typeof ExamQuestionTag.create;

  ContactMessage.create = (async (doc: Record<string, unknown>) => {
    contactCreateCalls += 1;
    lastContactCreated = doc;
    return { _id: VALID_OBJECT_ID, ...doc };
  }) as unknown as typeof ContactMessage.create;
});

async function api(path: string, init?: RequestInit) {
  return fetch(`${baseUrl}${path}`, init);
}

describe("health, 404, and CSRF protection", () => {
  it("GET /api/health returns status, env and X-Request-Id", async () => {
    const res = await api("/api/health", {
      headers: { "X-Request-Id": "health-check-1" },
    });
    assert.equal(res.status, 200);
    assert.equal(res.headers.get("x-request-id"), "health-check-1");
    const body = (await res.json()) as Record<string, unknown>;
    assert.equal(body.status, "ok");
    assert.equal(body.database, "connected");
    assert.equal(body.authConfigured, true);
    assert.equal(body.env, "development");
  });

  it("unknown /api route returns 404", async () => {
    const res = await api("/api/rota-que-nao-existe");
    assert.equal(res.status, 404);
  });

  it("blocks cross-origin writes and cookie-authenticated writes without Origin/Referer", async () => {
    const crossOrigin = await api("/api/questions", {
      method: "POST",
      headers: {
        Origin: "https://evil.example.com",
        "Content-Type": "application/json",
        Authorization: `Bearer ${adminToken}`,
      },
      body: JSON.stringify({}),
    });
    assert.equal(crossOrigin.status, 403);

    const cookieNoOrigin = await api("/api/auth/me/checklist", {
      method: "PUT",
      headers: {
        Cookie: `preparolimpia_session=${studentToken}`,
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ keys: ["a"] }),
    });
    assert.equal(cookieNoOrigin.status, 403);
  });
});

describe("RBAC and token revocation", () => {
  it("returns 401 without session or with revoked tokenVersion", async () => {
    for (const [method, path] of [
      ["GET", "/api/admin/overview"],
      ["GET", "/api/admin/questions"],
      ["POST", "/api/questions"],
      ["PATCH", `/api/questions/${VALID_OBJECT_ID}`],
      ["DELETE", `/api/questions/${VALID_OBJECT_ID}`],
      ["POST", "/api/exam-questions"],
      ["PATCH", `/api/exam-questions/${VALID_OBJECT_ID}`],
      ["DELETE", `/api/exam-questions/${VALID_OBJECT_ID}`],
      ["PUT", "/api/auth/me/checklist"],
      ["PUT", "/api/auth/me/progress"],
    ] as const) {
      const res = await api(path, { method });
      assert.equal(res.status, 401, `${method} ${path} should return 401 without token`);
    }

    userTokenVersions.set(STUDENT_ID, 1);
    const revokedRes = await api("/api/auth/me/checklist", {
      method: "PUT",
      headers: {
        Authorization: `Bearer ${revokedStudentToken}`,
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ keys: ["obmep:1"] }),
    });
    assert.equal(revokedRes.status, 401);
  });

  it("returns 403 for student role on all admin routes and question/exam mutations", async () => {
    const headers = {
      Authorization: `Bearer ${studentToken}`,
      "Content-Type": "application/json",
    };

    for (const [method, path] of [
      ["GET", "/api/admin/overview"],
      ["GET", "/api/admin/questions"],
      ["GET", "/api/admin/past-exams"],
      ["GET", "/api/admin/exam-questions"],
      ["GET", "/api/admin/contact"],
      ["POST", "/api/questions"],
      ["PATCH", `/api/questions/${VALID_OBJECT_ID}`],
      ["DELETE", `/api/questions/${VALID_OBJECT_ID}`],
      ["POST", "/api/exam-questions"],
      ["PATCH", `/api/exam-questions/${VALID_OBJECT_ID}`],
      ["DELETE", `/api/exam-questions/${VALID_OBJECT_ID}`],
    ] as const) {
      const res = await api(path, {
        method,
        headers,
        body: method === "GET" || method === "DELETE" ? undefined : JSON.stringify({}),
      });
      assert.equal(res.status, 403, `${method} ${path} should return 403 for student`);
    }
  });
});

describe("/api/questions filters, pagination, and admin mutations", () => {
  it("validates query parameters and returns paginated results excluding soft-deleted records", async () => {
    assert.equal((await api("/api/questions?olympiad=invalida")).status, 400);
    assert.equal((await api("/api/questions?difficulty=extrema")).status, 400);
    assert.equal((await api("/api/questions?page=0")).status, 400);
    assert.equal((await api("/api/questions?limit=51")).status, 400);
    assert.equal((await api("/api/questions/nao-e-object-id")).status, 400);
    assert.equal((await api(`/api/questions/${VALID_OBJECT_ID}`)).status, 404);

    const res = await api(
      "/api/questions?olympiad=obmep&difficulty=facil&topic=algebra&page=2&limit=10"
    );
    assert.equal(res.status, 200);
    const body = (await res.json()) as {
      total: number;
      page: number;
      limit: number;
      totalPages: number;
      items: unknown[];
    };
    assert.equal(body.total, 25);
    assert.equal(body.page, 2);
    assert.equal(body.limit, 10);
    assert.equal(body.totalPages, 3);
    assert.equal(lastQuestionSkip, 10);
    assert.equal(lastQuestionLimit, 10);
    assert.equal(lastQuestionFindFilter?.published, true);
    assert.equal(lastQuestionFindFilter?.olympiad, "obmep");
    assert.ok(Array.isArray(lastQuestionFindFilter?.$or));

    const enemRes = await api(
      "/api/questions?olympiad=enem&competency=c7&subtopic=ESTATISTICA&difficulty=facil"
    );
    assert.equal(enemRes.status, 200);
    assert.equal(lastQuestionFindFilter?.olympiad, "enem");
    assert.equal(lastQuestionFindFilter?.competency, "C7");
    assert.equal(lastQuestionFindFilter?.subtopic, "estatistica");
    assert.equal(lastQuestionFindFilter?.difficulty, "facil");

    const cactusRes = await api("/api/olympiads/cactus");
    assert.equal(cactusRes.status, 200);
    const cactusBody = (await cactusRes.json()) as { slug: string; title: string };
    assert.equal(cactusBody.slug, "cactus");

    const omifRes = await api("/api/olympiads/omif");
    assert.equal(omifRes.status, 200);
    const omifBody = (await omifRes.json()) as { slug: string; title: string };
    assert.equal(omifBody.slug, "omif");
  });

  it("allows admin to create sanitized question and validates Zod payload", async () => {
    const headers = {
      Authorization: `Bearer ${adminToken}`,
      "Content-Type": "application/json",
    };

    const invalid = await api("/api/questions", {
      method: "POST",
      headers,
      body: JSON.stringify({ title: "x" }),
    });
    assert.equal(invalid.status, 400);

    const valid = await api("/api/questions", {
      method: "POST",
      headers,
      body: JSON.stringify({
        title: "Inequação <script>alert(1)</script> simples",
        statement: "Encontre todos os inteiros tais que $x < 5$ e $x > 0$.",
        olympiad: "obmep",
        level: "Nível 1",
        topic: "algebra",
        difficulty: "facil",
        type: "multipla_escolha",
        options: [
          { label: "a", text: "1" },
          { label: "b", text: "4" },
        ],
        correctOption: "b",
        figure: {
          url: "/figures/reta.svg",
          alt: "Reta numérica simples",
        },
      }),
    });
    assert.equal(valid.status, 201);
    const created = (await valid.json()) as {
      title: string;
      statement: string;
      createdBy: string;
      correctOption: string;
      deletedAt: null;
    };
    assert.equal(/<script/i.test(created.title), false);
    assert.equal(created.statement.includes("$x < 5$"), true);
    assert.equal(created.createdBy, ADMIN_ID);
    assert.equal(created.correctOption, "B");
    assert.equal(created.deletedAt, null);
  });
});

describe("/api/exam-questions filters, summary, and validation", () => {
  it("validates filter parameters and supports multi-select + area=oba expansion", async () => {
    assert.equal((await api("/api/exam-questions?area=biologia")).status, 400);
    assert.equal((await api("/api/exam-questions?topic=invalido")).status, 400);
    assert.equal((await api("/api/exam-questions?olympiad=imo")).status, 400);
    assert.equal((await api("/api/exam-questions?year=1800")).status, 400);
    assert.equal((await api("/api/exam-questions?difficulty=impossivel")).status, 400);
    assert.equal((await api("/api/exam-questions/id-invalido")).status, 400);
    assert.equal((await api(`/api/exam-questions/${VALID_OBJECT_ID}`)).status, 404);

    const res = await api(
      "/api/exam-questions?area=oba&year=2024,2023&difficulty=facil&difficulty=medio&limit=999"
    );
    assert.equal(res.status, 200);
    assert.equal(lastExamTagLimit, 500);
    assert.ok(Array.isArray(lastExamTagFindFilter?.$and));
    const serialized = JSON.stringify(lastExamTagFindFilter);
    assert.equal(serialized.includes("astronomia"), true);
    assert.equal(serialized.includes("astronautica"), true);
    assert.equal(serialized.includes("2024"), true);
    assert.equal(serialized.includes("2023"), true);

    const summaryRes = await api("/api/exam-questions/summary?area=oba");
    assert.equal(summaryRes.status, 200);
    const summary = (await summaryRes.json()) as { counts: Record<string, number>; total: number };
    assert.equal(summary.counts["astronomia-base"], 3);
    assert.equal(summary.total, 3);
  });

  it("supports default limit=10, skip, hasMore and q search on /api/exam-questions", async () => {
    const res = await api("/api/exam-questions?q=OMIF%202026%20Q03&skip=10");
    assert.equal(res.status, 200);
    const body = (await res.json()) as {
      limit: number;
      skip: number;
      hasMore: boolean;
      items: unknown[];
    };
    assert.equal(body.limit, 10);
    assert.equal(body.skip, 10);
    assert.equal(typeof body.hasMore, "boolean");
    assert.equal(lastExamTagLimit, 10);
    assert.equal(lastQuestionSkip, 10);
    const serialized = JSON.stringify(lastExamTagFindFilter);
    assert.equal(serialized.includes("2026"), true);
    assert.equal(serialized.includes("questionNumber"), true);
  });

  it("contains complete verified OMIF and Cactus exams and question tags in seeds", () => {
    const examsPath = path.resolve("src/data/seeds/pastExams.json");
    const tagsPath = path.resolve("src/data/seeds/questionTags.json");
    const exams = JSON.parse(fs.readFileSync(examsPath, "utf8")) as Array<{
      olympiad: string;
      year: number;
      phase: string;
      level: string;
      examPdfUrl: string;
    }>;
    const tags = JSON.parse(fs.readFileSync(tagsPath, "utf8")) as Array<{
      olympiad: string;
      year: number;
      phase: string;
      level: string;
      questionNumber: number;
      topic: string;
    }>;

    const omifExams = exams.filter((e) => e.olympiad === "omif");
    const cactusExams = exams.filter((e) => e.olympiad === "cactus");
    assert.ok(omifExams.length >= 25, `Esperado >= 25 provas OMIF, obteve ${omifExams.length}`);
    assert.ok(cactusExams.length >= 12, `Esperado >= 12 provas Cactus, obteve ${cactusExams.length}`);

    const omifTags = tags.filter((t) => t.olympiad === "omif");
    const cactusTags = tags.filter((t) => t.olympiad === "cactus");
    assert.ok(omifTags.length >= 230, `Esperado >= 230 questões OMIF, obteve ${omifTags.length}`);
    assert.ok(cactusTags.length >= 70, `Esperado >= 70 questões Cactus, obteve ${cactusTags.length}`);

    // Garante unicidade na chave composta (olympiad, year, phase, level, questionNumber)
    const keys = new Set<string>();
    for (const t of tags) {
      const key = `${t.olympiad}|${t.year}|${t.phase}|${t.level}|${t.questionNumber}`;
      assert.equal(keys.has(key), false, `Chave duplicada em questionTags.json: ${key}`);
      keys.add(key);
    }
  });

  it("rejects non-http(s) URLs on POST /api/exam-questions", async () => {
    const res = await api("/api/exam-questions", {
      method: "POST",
      headers: {
        Authorization: `Bearer ${adminToken}`,
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        area: "matematica",
        olympiad: "obmep",
        year: 2024,
        phase: "1ª Fase",
        level: "Nível 1",
        questionNumber: 1,
        title: "Questão teste",
        topic: "algebra",
        examPdfUrl: "javascript:alert(1)",
      }),
    });
    assert.equal(res.status, 400);
  });
});

describe("/api/auth/me/checklist and /api/auth/me/progress", () => {
  it("validates, deduplicates, and scopes checklist updates to authenticated user", async () => {
    const headers = {
      Authorization: `Bearer ${studentToken}`,
      "Content-Type": "application/json",
    };

    const invalid = await api("/api/auth/me/checklist", {
      method: "PUT",
      headers,
      body: JSON.stringify({ keys: ["chave com espaço!"] }),
    });
    assert.equal(invalid.status, 400);

    const valid = await api("/api/auth/me/checklist", {
      method: "PUT",
      headers,
      body: JSON.stringify({
        userId: ADMIN_ID, // tentativa de IDOR deve ser ignorada
        keys: ["obmep:n1", "obmep:n1", "oba:lua"],
      }),
    });
    assert.equal(valid.status, 200);
    const body = (await valid.json()) as { completedChecklistKeys: string[] };
    assert.deepEqual(body.completedChecklistKeys, ["obmep:n1", "oba:lua"]);
    assert.equal(lastUserUpdate?.id, STUDENT_ID);
  });

  it("validates, deduplicates, clamps future dates, and scopes progress updates to authenticated user", async () => {
    const headers = {
      Authorization: `Bearer ${studentToken}`,
      "Content-Type": "application/json",
    };

    const invalid = await api("/api/auth/me/progress", {
      method: "PUT",
      headers,
      body: JSON.stringify({
        entries: [{ questionId: "q$invalid", correct: true }],
      }),
    });
    assert.equal(invalid.status, 400);

    const futureIso = new Date(Date.now() + 86_400_000 * 30).toISOString();
    const beforeCall = Date.now();
    const valid = await api("/api/auth/me/progress", {
      method: "PUT",
      headers,
      body: JSON.stringify({
        userId: ADMIN_ID, // tentativa de IDOR deve ser ignorada
        entries: [
          {
            questionId: "q-1",
            selectedOption: "A",
            correct: false,
            answeredAt: "2025-01-10T12:00:00.000Z",
          },
          {
            questionId: "q-1",
            selectedOption: "B",
            correct: true,
            answeredAt: futureIso,
          },
        ],
      }),
    });
    assert.equal(valid.status, 200);
    const body = (await valid.json()) as {
      questionProgress: Array<{
        questionId: string;
        selectedOption: string;
        correct: boolean;
        answeredAt: string;
      }>;
    };
    assert.equal(lastUserUpdate?.id, STUDENT_ID);
    assert.equal(body.questionProgress.length, 1);
    assert.equal(body.questionProgress[0].selectedOption, "B");
    assert.equal(body.questionProgress[0].correct, true);
    assert.equal(Date.parse(body.questionProgress[0].answeredAt) <= beforeCall + 5000, true);
  });

  it("validates, deduplicates, clamps dates, and scopes /api/auth/me/tracks to authenticated user", async () => {
    const unauth = await api("/api/auth/me/tracks", {
      method: "PUT",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ tracks: [] }),
    });
    assert.equal(unauth.status, 401);

    const headers = {
      Authorization: `Bearer ${studentToken}`,
      "Content-Type": "application/json",
    };

    const invalid = await api("/api/auth/me/tracks", {
      method: "PUT",
      headers,
      body: JSON.stringify({
        tracks: [{ trackId: "ID INVALIDO!", status: "active", completedStepIds: [] }],
      }),
    });
    assert.equal(invalid.status, 400);

    const emptyPayload = await api("/api/auth/me/tracks", {
      method: "PUT",
      headers,
      body: JSON.stringify({}),
    });
    assert.equal(emptyPayload.status, 400);

    const futureIso = new Date(Date.now() + 86_400_000 * 30).toISOString();
    const futureDateKey = "2099-12-31";
    const beforeCall = Date.now();
    const valid = await api("/api/auth/me/tracks", {
      method: "PUT",
      headers,
      body: JSON.stringify({
        userId: ADMIN_ID, // tentativa de IDOR deve ser ignorada
        tracks: [
          {
            trackId: "obmep-anual",
            status: "active",
            completedStepIds: ["obmep-m1-e1", "obmep-m1-e1"],
            updatedAt: futureIso,
          },
          {
            trackId: "obmep-anual",
            status: "paused",
            completedStepIds: ["obmep-m1-e1", "obmep-m1-e2"],
            updatedAt: futureIso,
          },
        ],
        goals: {
          weeklyQuestionsTarget: 15,
          weeklyVideosTarget: 3,
          weeklyModulesTarget: 2,
          timezone: "America/Sao_Paulo",
        },
        activityDates: ["2025-02-01", "2025-02-01", futureDateKey],
      }),
    });
    assert.equal(valid.status, 200);
    assert.equal(lastUserUpdate?.id, STUDENT_ID);

    const body = (await valid.json()) as {
      trackProgress: Array<{
        trackId: string;
        status: string;
        completedStepIds: string[];
        updatedAt: string;
      }>;
      studyGoals: {
        weeklyQuestionsTarget: number;
        weeklyVideosTarget: number;
        weeklyModulesTarget: number;
        timezone: string;
      };
      studyActivityDates: string[];
    };
    assert.equal(body.trackProgress.length, 1);
    assert.equal(body.trackProgress[0].status, "paused");
    assert.deepEqual(body.trackProgress[0].completedStepIds, [
      "obmep-m1-e1",
      "obmep-m1-e2",
    ]);
    assert.equal(Date.parse(body.trackProgress[0].updatedAt) <= beforeCall + 5000, true);
    assert.equal(body.studyGoals.weeklyQuestionsTarget, 15);
    assert.equal(body.studyGoals.timezone, "America/Sao_Paulo");
    assert.deepEqual(body.studyActivityDates, ["2025-02-01"]);
  });
});

describe("/api/contact validation, honeypot, and sanitization", () => {
  // Mantém 4 requisições no total (limite contactLimiter = 5 / 15 min)
  it("rejects missing LGPD consent and invalid email/message", async () => {
    const noConsent = await api("/api/contact", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        name: "Ana",
        email: "ana@exemplo.com",
        subject: "duvida",
        message: "Gostaria de tirar uma dúvida sobre a OBMEP.",
        consentLgpd: false,
      }),
    });
    assert.equal(noConsent.status, 400);

    const badFields = await api("/api/contact", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        name: "Ana",
        email: "email-invalido",
        subject: "duvida",
        message: "Curta",
        consentLgpd: true,
      }),
    });
    assert.equal(badFields.status, 400);
  });

  it("silently absorbs honeypot spam without persisting", async () => {
    const spam = await api("/api/contact", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        name: "Bot",
        email: "bot@spam.example",
        subject: "outro",
        message: "Compre agora mesmo clicando neste link suspeito.",
        consentLgpd: true,
        website: "https://spam.example",
      }),
    });
    assert.equal(spam.status, 201);
    assert.equal(contactCreateCalls, 0);
  });

  it("sanitizes HTML and persists valid contact message without storing raw IP", async () => {
    const ok = await api("/api/contact", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        name: "<b>Maria</b> Silva",
        email: "MARIA@EXEMPLO.COM",
        subject: "erro-questao",
        message: "Encontrei um detalhe <script>alert(1)</script> na questão 3.",
        consentLgpd: true,
      }),
    });
    assert.equal(ok.status, 201);
    assert.equal(contactCreateCalls, 1);
    assert.equal(lastContactCreated?.name, "Maria Silva");
    assert.equal(lastContactCreated?.email, "maria@exemplo.com");
    assert.equal(/<script/i.test(String(lastContactCreated?.message)), false);
    assert.equal(lastContactCreated?.status, "new");
    assert.equal("ip" in (lastContactCreated || {}), false);
  });
});
