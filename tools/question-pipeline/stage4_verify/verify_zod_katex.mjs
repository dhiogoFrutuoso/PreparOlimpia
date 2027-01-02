/**
 * Valida questões em staging diretamente contra:
 *  1. createQuestionSchema e sanitizeQuestionPayload reais do servidor (server/src/lib/questionSchemas.ts)
 *  2. Parser exato de MathText.tsx + katex.renderToString(..., { throwOnError: true })
 *
 * Executar a partir da raiz do repo via:
 *   node --import ./server/node_modules/tsx/dist/loader.mjs tools/question-pipeline/stage4_verify/verify_zod_katex.mjs <staging.json>
 */

import fs from "node:fs";
import path from "node:path";
import { createRequire } from "node:module";
import {
  createQuestionSchema,
  sanitizeQuestionPayload,
} from "../../../server/src/lib/questionSchemas.ts";

const require = createRequire(import.meta.url);
const katex = require(path.resolve("client/node_modules/katex/dist/katex.js"));

function findClosingInlineDollar(input, start) {
  for (let i = start; i < input.length; i += 1) {
    const ch = input[i];
    if (ch === "\n") return -1;
    if (ch === "\\" && i + 1 < input.length) {
      i += 1;
      continue;
    }
    if (ch === "$") {
      const prev = input[i - 1];
      const next = input[i + 1];
      if (/\s/.test(prev)) return -1;
      if (next !== undefined && /\d/.test(next)) continue;
      return i;
    }
  }
  return -1;
}

function findClosingBlockDollar(input, start) {
  for (let i = start; i < input.length - 1; i += 1) {
    if (input[i] === "\\" && i + 1 < input.length) {
      i += 1;
      continue;
    }
    if (input[i] === "$" && input[i + 1] === "$") {
      return i;
    }
  }
  return -1;
}

function extractMathSegments(input) {
  const segments = [];
  let i = 0;
  while (i < input.length) {
    const ch = input[i];
    const next = input[i + 1];
    if (ch === "\\" && next === "$") {
      i += 2;
      continue;
    }
    if (ch === "$" && next === "$") {
      const closeIdx = findClosingBlockDollar(input, i + 2);
      if (closeIdx > i + 2) {
        segments.push({ kind: "block", value: input.slice(i + 2, closeIdx).trim() });
        i = closeIdx + 2;
        continue;
      }
      i += 2;
      continue;
    }
    if (ch === "$" && next !== undefined && !/\s/.test(next) && next !== "$") {
      const closeIdx = findClosingInlineDollar(input, i + 1);
      if (closeIdx > i + 1) {
        segments.push({ kind: "inline", value: input.slice(i + 1, closeIdx).trim() });
        i = closeIdx + 1;
        continue;
      }
    }
    i += 1;
  }
  return segments;
}

function validateKatexField(fieldName, text) {
  const errors = [];
  if (!text || typeof text !== "string") return errors;

  // Verifica se há delimitadores $$ não fechados
  const blockCount = (text.match(/(?<!\\)\$\$/g) || []).length;
  if (blockCount % 2 !== 0) {
    errors.push(`${fieldName}: delimitador $$ desbalanceado.`);
  }

  const segments = extractMathSegments(text);
  for (const seg of segments) {
    try {
      katex.renderToString(seg.value, {
        displayMode: seg.kind === "block",
        throwOnError: true,
        trust: false,
        strict: "ignore",
        maxExpand: 500,
        maxSize: 10,
      });
    } catch (err) {
      errors.push(`${fieldName}: erro KaTeX em "${seg.value.slice(0, 60)}": ${err.message}`);
    }
  }
  return errors;
}

const inputPath = process.argv[2];
if (!inputPath) {
  console.error("Uso: verify_zod_katex.mjs <staging_batch.json>");
  process.exit(2);
}

const raw = JSON.parse(fs.readFileSync(inputPath, "utf8"));
const items = Array.isArray(raw) ? raw : raw.candidates || [];

const results = [];
let allOk = true;

for (const item of items) {
  const candidateId = item.candidateId || item.title || "unknown";
  const q = item.question || item;
  const errors = [];

  const parsed = createQuestionSchema.safeParse(q);
  if (!parsed.success) {
    for (const issue of parsed.error.issues) {
      errors.push(`Zod [${issue.path.join(".")}]: ${issue.message}`);
    }
  } else {
    const sanitized = sanitizeQuestionPayload(parsed.data);
    // Garante que a sanitização não amputou conteúdo inesperado
    if (sanitized.statement !== parsed.data.statement) {
      errors.push("Sanitização alterou o enunciado (possível tag HTML ou caractere de controle).");
    }
    if (sanitized.authorSolution !== parsed.data.authorSolution) {
      errors.push("Sanitização alterou authorSolution.");
    }
    errors.push(...validateKatexField("title", sanitized.title));
    errors.push(...validateKatexField("statement", sanitized.statement));
    errors.push(...validateKatexField("hint", sanitized.hint));
    errors.push(...validateKatexField("authorSolution", sanitized.authorSolution));
    if (Array.isArray(sanitized.options)) {
      for (const opt of sanitized.options) {
        errors.push(...validateKatexField(`option[${opt.label}]`, opt.text));
      }
    }
  }

  const ok = errors.length === 0;
  if (!ok) allOk = false;
  results.push({ candidateId, ok, errors });
}

console.log(JSON.stringify({ allOk, count: results.length, results }, null, 2));
if (!allOk) process.exit(1);
