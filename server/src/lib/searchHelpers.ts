import { sanitizeText } from "./security.js";

const MAX_SEARCH_LENGTH = 100;
const MAX_TOKENS = 6;

const ACCENT_MAP: Record<string, string> = {
  a: "[aáàâãä]",
  e: "[eéèêë]",
  i: "[iíìîï]",
  o: "[oóòôõö]",
  u: "[uúùûü]",
  c: "[cç]",
};

export function normalizeSearchText(value: string): string {
  return value
    .normalize("NFD")
    .replace(/[\u0300-\u036f]/g, "")
    .toLowerCase()
    .trim();
}

export function sanitizeSearchQuery(raw: unknown): string {
  if (typeof raw !== "string") return "";
  return sanitizeText(raw).replace(/\s+/g, " ").trim().slice(0, MAX_SEARCH_LENGTH);
}

export function tokenizeSearchQuery(query: string): string[] {
  const norm = normalizeSearchText(query);
  if (!norm) return [];
  return norm
    .split(/\s+/)
    .map((t) => t.trim())
    .filter(Boolean)
    .slice(0, MAX_TOKENS);
}

function escapeRegexChar(ch: string): string {
  return ch.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
}

/**
 * Builds an accent-insensitive, case-insensitive MongoDB-safe RegExp for a single token.
 * Token length is bounded to prevent ReDoS.
 */
export function buildAccentInsensitiveRegex(token: string): RegExp {
  const clean = normalizeSearchText(token).slice(0, 48);
  let pattern = "";
  for (const ch of clean) {
    pattern += ACCENT_MAP[ch] || escapeRegexChar(ch);
  }
  return new RegExp(pattern, "i");
}

/**
 * Extracts a question number if the token looks like "q3", "q03", "#12", or "12" (1..100).
 */
export function parseQuestionNumberToken(token: string): number | null {
  const norm = normalizeSearchText(token);
  const m = /^(?:q|#)?0*(\d{1,3})$/.exec(norm);
  if (!m) return null;
  const n = Number.parseInt(m[1], 10);
  return Number.isInteger(n) && n >= 1 && n <= 100 ? n : null;
}

/**
 * Extracts a 4-digit year if the token looks like 1979..2100.
 */
export function parseYearToken(token: string): number | null {
  const norm = normalizeSearchText(token);
  if (!/^\d{4}$/.test(norm)) return null;
  const y = Number.parseInt(norm, 10);
  return Number.isInteger(y) && y >= 1979 && y <= 2100 ? y : null;
}

/**
 * Checks whether all search tokens match a list of candidate text fields (accent-insensitive).
 */
export function matchesAllSearchTokens(
  query: string,
  fields: Array<string | number | undefined | null>
): boolean {
  const tokens = tokenizeSearchQuery(query);
  if (tokens.length === 0) return true;
  const haystack = fields
    .filter((v): v is string | number => v !== undefined && v !== null && String(v).trim().length > 0)
    .map((v) => normalizeSearchText(String(v)))
    .join(" ");
  return tokens.every((token) => haystack.includes(token));
}
