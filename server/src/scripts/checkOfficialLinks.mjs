import fs from "node:fs/promises";
import path from "node:path";
import { fileURLToPath } from "node:url";
import dotenv from "dotenv";

dotenv.config();

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const SEEDS_DIR = path.resolve(__dirname, "../data/seeds");
const PAST_EXAMS_SEED = path.join(SEEDS_DIR, "pastExams.json");
const QUESTION_TAGS_SEED = path.join(SEEDS_DIR, "questionTags.json");

const URL_FIELDS = [
  "examPdfUrl",
  "answerKeyUrl",
  "solutionUrl",
  "officialPortalUrl",
];

function parseArgs(argv) {
  const opts = {
    source: "auto", // auto | seeds | db
    timeoutMs: 8000,
    concurrency: 8,
    maxUrls: Infinity,
    jsonOut: "",
    failOnBroken: true,
  };

  for (const arg of argv) {
    if (arg.startsWith("--source=")) {
      const value = arg.slice("--source=".length).trim().toLowerCase();
      if (["auto", "seeds", "db"].includes(value)) opts.source = value;
    } else if (arg.startsWith("--timeout=")) {
      const parsed = Number.parseInt(arg.slice("--timeout=".length), 10);
      if (Number.isFinite(parsed) && parsed >= 500 && parsed <= 60_000) {
        opts.timeoutMs = parsed;
      }
    } else if (arg.startsWith("--concurrency=")) {
      const parsed = Number.parseInt(arg.slice("--concurrency=".length), 10);
      if (Number.isFinite(parsed) && parsed >= 1 && parsed <= 32) {
        opts.concurrency = parsed;
      }
    } else if (arg.startsWith("--max-urls=")) {
      const parsed = Number.parseInt(arg.slice("--max-urls=".length), 10);
      if (Number.isFinite(parsed) && parsed >= 1) {
        opts.maxUrls = parsed;
      }
    } else if (arg.startsWith("--json=")) {
      opts.jsonOut = arg.slice("--json=".length).trim();
    } else if (arg === "--no-fail") {
      opts.failOnBroken = false;
    }
  }

  return opts;
}

function isHttpUrl(raw) {
  if (typeof raw !== "string") return false;
  const trimmed = raw.trim();
  if (!trimmed) return false;
  try {
    const parsed = new URL(trimmed);
    return parsed.protocol === "https:" || parsed.protocol === "http:";
  } catch {
    return false;
  }
}

function registerUrl(map, rawUrl, ref) {
  if (!isHttpUrl(rawUrl)) return;
  const normalized = rawUrl.trim();
  let entry = map.get(normalized);
  if (!entry) {
    entry = { url: normalized, refs: [] };
    map.set(normalized, entry);
  }
  if (entry.refs.length < 5) {
    entry.refs.push(ref);
  }
}

function collectFromRecords(map, collectionName, records) {
  for (const record of records) {
    const label = [
      collectionName,
      record.olympiad || "desconhecida",
      record.year ?? "s/a",
      record.level || "",
      record.questionNumber ? `Q${record.questionNumber}` : "",
    ]
      .filter(Boolean)
      .join(":");

    for (const field of URL_FIELDS) {
      if (record[field]) {
        registerUrl(map, record[field], `${label}#${field}`);
      }
    }
  }
}

async function loadFromSeeds(map) {
  const [pastExamsRaw, questionTagsRaw] = await Promise.all([
    fs.readFile(PAST_EXAMS_SEED, "utf8").catch(() => "[]"),
    fs.readFile(QUESTION_TAGS_SEED, "utf8").catch(() => "[]"),
  ]);

  const pastExams = JSON.parse(pastExamsRaw);
  const questionTags = JSON.parse(questionTagsRaw);

  collectFromRecords(map, "PastExam(seed)", Array.isArray(pastExams) ? pastExams : []);
  collectFromRecords(
    map,
    "ExamQuestionTag(seed)",
    Array.isArray(questionTags) ? questionTags : []
  );

  return {
    source: "seeds",
    pastExamCount: Array.isArray(pastExams) ? pastExams.length : 0,
    examQuestionTagCount: Array.isArray(questionTags) ? questionTags.length : 0,
  };
}

async function loadFromDatabase(map, mongoUri) {
  const { default: mongoose } = await import("mongoose");
  await mongoose.connect(mongoUri, {
    serverSelectionTimeoutMS: 5000,
    bufferCommands: false,
  });

  try {
    const db = mongoose.connection.db;
    const projection = {
      olympiad: 1,
      year: 1,
      level: 1,
      questionNumber: 1,
      examPdfUrl: 1,
      answerKeyUrl: 1,
      solutionUrl: 1,
      officialPortalUrl: 1,
    };

    const [pastExams, questionTags] = await Promise.all([
      db.collection("pastexams").find({}, { projection }).toArray(),
      db.collection("examquestiontags").find({}, { projection }).toArray(),
    ]);

    collectFromRecords(map, "PastExam", pastExams);
    collectFromRecords(map, "ExamQuestionTag", questionTags);

    return {
      source: "mongodb",
      pastExamCount: pastExams.length,
      examQuestionTagCount: questionTags.length,
    };
  } finally {
    await mongoose.disconnect().catch(() => undefined);
  }
}

async function requestWithTimeout(url, method, timeoutMs) {
  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), timeoutMs);
  const startedAt = Date.now();

  try {
    const headers = {
      "User-Agent": "Mozilla/5.0 (compatible; PreparOlimpiaLinkChecker/1.0)",
      ...(method === "GET" ? { Range: "bytes=0-0" } : {}),
    };
    const response = await fetch(url, {
      method,
      redirect: "follow",
      headers,
      signal: controller.signal,
    });
    const durationMs = Date.now() - startedAt;
    // Fecha imediatamente o corpo em GET para não baixar PDFs inteiros.
    if (response.body) {
      response.body.cancel().catch(() => undefined);
    }
    return {
      ok: true,
      method,
      status: response.status,
      durationMs,
      finalUrl: response.url,
    };
  } catch (err) {
    const durationMs = Date.now() - startedAt;
    const isTimeout = err instanceof Error && err.name === "AbortError";
    return {
      ok: false,
      method,
      status: null,
      durationMs,
      error: isTimeout
        ? `timeout (${timeoutMs}ms)`
        : err instanceof Error
          ? err.message
          : String(err),
    };
  } finally {
    clearTimeout(timer);
  }
}

async function checkSingleUrl(entry, timeoutMs) {
  const head = await requestWithTimeout(entry.url, "HEAD", timeoutMs);
  let result = head;

  // Muitos servidores (Google Drive, S3, portais institucionais) bloqueiam ou não implementam HEAD.
  const shouldFallbackToGet =
    !head.ok ||
    head.status === 400 ||
    head.status === 403 ||
    head.status === 405 ||
    head.status === 501;

  if (shouldFallbackToGet) {
    const get = await requestWithTimeout(entry.url, "GET", timeoutMs);
    if (get.ok || !head.ok) {
      result = get;
    }
  }

  let classification = "broken";
  if (result.ok) {
    if (result.status >= 200 && result.status < 400) {
      classification = "ok";
    } else if (result.status === 403 || result.status === 429) {
      classification = "warn";
    } else {
      classification = "broken";
    }
  }

  return {
    url: entry.url,
    classification,
    status: result.status,
    method: result.method,
    durationMs: result.durationMs,
    error: result.ok ? "" : result.error,
    refs: entry.refs,
  };
}

async function runWithConcurrency(items, concurrency, worker) {
  const results = new Array(items.length);
  let nextIndex = 0;

  async function consume() {
    while (true) {
      const idx = nextIndex++;
      if (idx >= items.length) return;
      results[idx] = await worker(items[idx], idx);
    }
  }

  const workers = Array.from({ length: Math.min(concurrency, items.length) }, () =>
    consume()
  );
  await Promise.all(workers);
  return results;
}

async function main() {
  const opts = parseArgs(process.argv.slice(2));
  const urlMap = new Map();
  const mongoUri = (process.env.MONGODB_URI || "").trim();

  let meta;
  if (opts.source === "db") {
    if (!mongoUri) {
      console.error("[check:links] MONGODB_URI não definido para --source=db.");
      process.exit(1);
    }
    meta = await loadFromDatabase(urlMap, mongoUri);
  } else if (opts.source === "seeds") {
    meta = await loadFromSeeds(urlMap);
  } else if (mongoUri) {
    try {
      meta = await loadFromDatabase(urlMap, mongoUri);
    } catch (err) {
      console.warn(
        `[check:links] Falha ao consultar MongoDB (${err instanceof Error ? err.message : err}). Usando seeds JSON.`
      );
      meta = await loadFromSeeds(urlMap);
    }
  } else {
    meta = await loadFromSeeds(urlMap);
  }

  const allEntries = Array.from(urlMap.values());
  const targets =
    Number.isFinite(opts.maxUrls) && opts.maxUrls < allEntries.length
      ? allEntries.slice(0, opts.maxUrls)
      : allEntries;

  console.log(
    `[check:links] Fonte: ${meta.source} | PastExam: ${meta.pastExamCount} | ExamQuestionTag: ${meta.examQuestionTagCount}`
  );
  console.log(
    `[check:links] URLs únicas: ${allEntries.length} | Checando: ${targets.length} (concorrência=${opts.concurrency}, timeout=${opts.timeoutMs}ms)`
  );

  if (targets.length === 0) {
    console.log("[check:links] Nenhuma URL encontrada para verificar.");
    return;
  }

  const startedAt = Date.now();
  const results = await runWithConcurrency(targets, opts.concurrency, (entry) =>
    checkSingleUrl(entry, opts.timeoutMs)
  );
  const elapsedSec = ((Date.now() - startedAt) / 1000).toFixed(1);

  const ok = results.filter((r) => r.classification === "ok");
  const warned = results.filter((r) => r.classification === "warn");
  const broken = results.filter((r) => r.classification === "broken");

  const report = {
    checkedAt: new Date().toISOString(),
    source: meta.source,
    durationSeconds: Number(elapsedSec),
    totals: {
      discoveredUnique: allEntries.length,
      checked: results.length,
      ok: ok.length,
      warn: warned.length,
      broken: broken.length,
    },
    broken,
    warned,
  };

  console.log(
    `[check:links] Concluído em ${elapsedSec}s — OK: ${ok.length} | Alertas (403/429): ${warned.length} | Quebrados: ${broken.length}`
  );

  if (warned.length > 0) {
    console.log("\n[check:links] Alertas para revisão manual:");
    for (const item of warned) {
      console.log(`  - [HTTP ${item.status}] ${item.url} (${item.refs.join(", ")})`);
    }
  }

  if (broken.length > 0) {
    console.log("\n[check:links] Links quebrados / inacessíveis:");
    for (const item of broken) {
      const reason = item.status !== null ? `HTTP ${item.status}` : item.error;
      console.log(`  - [${reason}] ${item.url} (${item.refs.join(", ")})`);
    }
  }

  if (opts.jsonOut) {
    const outPath = path.resolve(process.cwd(), opts.jsonOut);
    await fs.mkdir(path.dirname(outPath), { recursive: true });
    await fs.writeFile(outPath, JSON.stringify(report, null, 2) + "\n", "utf8");
    console.log(`[check:links] Relatório JSON salvo em ${outPath}`);
  }

  if (broken.length > 0 && opts.failOnBroken) {
    process.exitCode = 1;
  }
}

main().catch((err) => {
  console.error("[check:links] Erro inesperado:", err instanceof Error ? err.message : err);
  process.exit(1);
});
