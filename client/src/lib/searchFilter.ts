/**
 * Utilitário compartilhado de busca tolerante a acentos, maiúsculas e múltiplos termos.
 * Usado nas listas locais (trilhas, cursos OBAFOG, fallback offline e filtros no cliente).
 */
export function normalizeSearchText(value: string): string {
  return value
    .normalize("NFD")
    .replace(/[\u0300-\u036f]/g, "")
    .toLowerCase()
    .trim();
}

export function tokenizeSearchQuery(raw: string | undefined): string[] {
  if (!raw) return [];
  const normalized = normalizeSearchText(raw.slice(0, 120));
  if (!normalized) return [];
  return normalized.split(/\s+/).filter(Boolean).slice(0, 8);
}

/**
 * Extrai número de questão quando o usuário busca por "Q03", "q3", "nº 3", "#3" ou "3".
 */
export function parseQuestionNumberToken(token: string): number | null {
  const match = token.match(/^(?:q|questao|num|n|#)?0*(\d{1,3})$/i);
  if (!match) return null;
  const num = Number.parseInt(match[1], 10);
  return Number.isInteger(num) && num >= 1 && num <= 200 ? num : null;
}

export function matchesSearchTokens(
  tokens: string[],
  fields: Array<string | number | undefined | null>,
  questionNumber?: number
): boolean {
  if (tokens.length === 0) return true;
  const haystack = normalizeSearchText(
    fields
      .filter((v) => v !== undefined && v !== null && String(v).trim().length > 0)
      .join(" ")
  );

  return tokens.every((token) => {
    if (haystack.includes(token)) return true;
    if (questionNumber !== undefined) {
      const qNum = parseQuestionNumberToken(token);
      if (qNum !== null && questionNumber === qNum) return true;
    }
    return false;
  });
}
