"""Estágio 6 — Auditoria Anti-Plágio Global (1 contra Todas) — v1.1 Reapertada.

Compara CADA questão candidata em staging contra:
  1. TODO o corpus oficial (todas as 4.259 `examquestiontags` + todos os enunciados oficiais
     extraídos de PDFs de todas as olimpíadas, anos e níveis);
  2. TODAS as questões autorais já salvas na coleção `questions` do MongoDB;
  3. TODAS as demais questões autorais em staging (deduplicação intra-lote e entre lotes).

Camadas (configuráveis em `tools/question-pipeline/config/thresholds.json`):
  - TF-IDF Palavras (1–2 grams) + cosseno (oficial >= 0.28 bloqueia)
  - TF-IDF Caracteres (3–5 grams char_wb) + cosseno
  - Bloqueio de n-grams literais (5-grams consecutivos, com whitelist mínima estritamente
    restrita a conectivos gramaticais e expressões matemáticas/científicas inevitáveis)
  - 4-grams de palavras de conteúdo (sem stopwords/dígitos)
  - RapidFuzz (partial_ratio + token_set_ratio)
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path
from typing import Any

import numpy as np
from rapidfuzz import fuzz
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import linear_kernel

PIPELINE_ROOT = Path(__file__).resolve().parents[1]
if str(PIPELINE_ROOT) not in sys.path:
    sys.path.insert(0, str(PIPELINE_ROOT))

from common.checkpoint import WORK_DIR
from common.db import get_database, get_mongo_client
from common.schemas import AuditResult, CollisionDetail, StagedCandidate

THRESHOLDS_PATH = PIPELINE_ROOT / "config" / "thresholds.json"
OFFICIAL_CORPUS_PATH = WORK_DIR / "01_official_restricted" / "official_corpus.jsonl"
AUDIT_REPORTS_DIR = WORK_DIR / "04_audit_reports"

STOPWORDS_PT = {
    "a", "as", "o", "os", "um", "uma", "uns", "umas", "de", "do", "da", "dos", "das",
    "em", "no", "na", "nos", "nas", "por", "para", "com", "sem", "sob", "sobre",
    "e", "ou", "mas", "que", "se", "ao", "aos", "pelo", "pela", "pelos", "pelas",
    "qual", "quais", "quanto", "quantos", "quantas", "como", "onde", "quando",
    "ser", "sao", "eh", "foi", "esta", "estao", "tem", "ha", "entre", "ate",
    "seu", "sua", "seus", "suas", "esse", "essa", "esses", "essas", "este", "esta",
    "cada", "todo", "toda", "todos", "todas", "mais", "menos", "muito", "muitos",
    "nao", "sim", "ja", "ainda", "tambem", "assim", "entao", "pois", "logo",
}

# Whitelist estritamente limitada a conectivos de enunciado e expressões matemáticas/científicas inevitáveis
VERBATIM_5GRAM_WHITELIST: set[tuple[str, ...]] = {
    ("qual", "e", "o", "valor", "de"),
    ("qual", "e", "o", "valor", "do"),
    ("qual", "e", "o", "valor", "da"),
    ("qual", "e", "o", "maior", "valor"),
    ("qual", "e", "o", "menor", "valor"),
    ("e", "a", "soma", "dos", "algarismos"),
    ("para", "todo", "inteiro", "positivo", "n"),
    ("o", "menor", "inteiro", "positivo", "n"),
    ("da", "esquerda", "para", "a", "direita"),
    ("qual", "e", "a", "area", "do"),
    ("qual", "e", "a", "area", "da"),
    ("qual", "e", "a", "area", "total"),
    ("qual", "e", "o", "volume", "total"),
    ("qual", "e", "o", "perimetro", "do"),
    ("qual", "e", "o", "perimetro", "da"),
    ("qual", "e", "o", "menor", "numero"),
    ("qual", "e", "o", "maior", "numero"),
    ("qual", "e", "o", "numero", "maximo"),
    ("e", "o", "numero", "maximo", "de"),
    ("qual", "e", "o", "numero", "minimo"),
    ("e", "o", "numero", "minimo", "de"),
    ("a", "uma", "velocidade", "media", "de"),
    ("ilustrado", "na", "figura", "a", "seguir"),
    ("mostrado", "na", "figura", "a", "seguir"),
    ("representado", "na", "figura", "a", "seguir"),
    ("qual", "e", "a", "quantidade", "minima"),
    ("e", "a", "quantidade", "minima", "de"),
    ("qual", "e", "a", "quantidade", "maxima"),
    ("e", "a", "quantidade", "maxima", "de"),
    ("qual", "e", "o", "numero", "de"),
    ("qual", "e", "a", "soma", "dos"),
    ("qual", "e", "a", "soma", "das"),
    ("qual", "e", "a", "probabilidade", "de"),
    ("qual", "a", "probabilidade", "de", "que"),
    ("e", "a", "probabilidade", "de", "que"),
    ("qual", "e", "o", "resto", "da"),
    ("o", "resto", "da", "divisao", "de"),
    ("o", "resto", "da", "divisao", "por"),
    ("determine", "todos", "os", "numeros", "inteiros"),
    ("determine", "todos", "os", "numeros", "reais"),
    ("determine", "todos", "os", "valores", "de"),
    ("determine", "todos", "os", "polinomios", "p"),
    ("para", "quaisquer", "numeros", "reais", "x"),
    ("quaisquer", "numeros", "reais", "x", "e"),
    ("numeros", "reais", "x", "e", "y"),
    ("para", "todo", "numero", "inteiro", "positivo"),
    ("sejam", "a", "b", "e", "c"),
    ("a", "soma", "dos", "algarismos", "de"),
    ("a", "soma", "dos", "algarismos", "das"),
    ("a", "soma", "dos", "algarismos", "dos"),
    ("e", "igual", "a", "soma", "dos"),
    ("e", "igual", "a", "soma", "das"),
    ("a", "soma", "dos", "angulos", "internos"),
    ("com", "coeficientes", "reais", "tais", "que"),
    ("o", "numero", "de", "maneiras", "de"),
    ("de", "acordo", "com", "a", "figura"),
    ("em", "relacao", "ao", "eixo", "de"),
    ("a", "terceira", "lei", "de", "kepler"),
    ("pela", "terceira", "lei", "de", "kepler"),
    ("terceira", "lei", "de", "kepler", "e"),
    ("e", "o", "menor", "numero", "de"),
    ("e", "o", "maior", "numero", "de"),
    ("o", "menor", "numero", "possivel", "de"),
    ("o", "maior", "numero", "possivel", "de"),
    ("sabendo", "que", "o", "perimetro", "de"),
    ("sabendo", "que", "a", "area", "de"),
    ("sabendo", "que", "a", "soma", "dos"),
    ("conforme", "mostrado", "na", "figura", "abaixo"),
    ("ao", "redor", "de", "uma", "mesma"),
}


def normalize_for_audit(text: str) -> str:
    raw = text or ""
    raw = re.sub(r"\\(text|operatorname|dfrac|frac|quad|left|right)\b", " ", raw)
    raw = raw.replace("$", " ").replace("{", " ").replace("}", " ").replace("\\", " ")
    raw = unicodedata.normalize("NFKD", raw)
    raw = "".join(ch for ch in raw if not unicodedata.combining(ch))
    raw = raw.lower()
    raw = re.sub(r"[^a-z0-9\s]", " ", raw)
    raw = re.sub(r"\s+", " ", raw).strip()
    return raw


UNIT_TOKENS = {"cm", "mm", "dm", "km", "kg", "mg", "ml", "ua", "hz", "kw", "mw", "min", "seg"}


def _is_whitelisted_ngram(gram: tuple[str, ...]) -> bool:
    if gram in VERBATIM_5GRAM_WHITELIST:
        return True
    # Ignora sequências puramente numéricas/variáveis curtas (ex.: "1 2 3 4 5", "a b c d e")
    if all(tok.isdigit() or len(tok) == 1 for tok in gram):
        return True
    # Ignora 5-grams que contêm no máximo 1 palavra de conteúdo (4+ conectivos/números/unidades)
    content_tokens = [
        t for t in gram
        if t not in STOPWORDS_PT and t not in UNIT_TOKENS and not t.isdigit() and len(t) > 1
    ]
    if len(content_tokens) <= 1:
        return True
    return False


def extract_ngrams(norm_text: str, n: int = 5, *, filter_whitelist: bool = True) -> set[tuple[str, ...]]:
    tokens = norm_text.split()
    if len(tokens) < n:
        return set()
    out: set[tuple[str, ...]] = set()
    for i in range(len(tokens) - n + 1):
        gram = tuple(tokens[i : i + n])
        if all(tok.isdigit() for tok in gram):
            continue
        if filter_whitelist and n == 5 and _is_whitelisted_ngram(gram):
            continue
        out.add(gram)
    return out


def extract_content_ngrams(norm_text: str, n: int = 4) -> set[tuple[str, ...]]:
    tokens = [t for t in norm_text.split() if t not in STOPWORDS_PT and not t.isdigit() and len(t) > 1]
    if len(tokens) < n:
        return set()
    return {tuple(tokens[i : i + n]) for i in range(len(tokens) - n + 1)}


def candidate_full_text(cand: StagedCandidate) -> str:
    q = cand.question
    opts = " ".join(o.text for o in q.options)
    return f"{q.title}\n{q.statement}\n{opts}".strip()


def load_official_corpus(verbatim_n: int = 5) -> list[dict[str, Any]]:
    if not OFFICIAL_CORPUS_PATH.exists():
        raise FileNotFoundError(
            f"Corpus oficial não encontrado em {OFFICIAL_CORPUS_PATH}. Execute Stage 1 primeiro."
        )
    docs: list[dict[str, Any]] = []
    with OFFICIAL_CORPUS_PATH.open("r", encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            rec = json.loads(line)
            norm = normalize_for_audit(rec.get("text", ""))
            if not norm:
                continue
            rec["norm"] = norm
            rec["ngrams_v"] = extract_ngrams(norm, verbatim_n, filter_whitelist=True)
            rec["content4"] = extract_content_ngrams(norm, 4)
            docs.append(rec)
    return docs


def load_mongo_author_questions(verbatim_n: int = 5) -> list[dict[str, Any]]:
    docs: list[dict[str, Any]] = []
    client = get_mongo_client()
    try:
        db = get_database(client)
        cursor = db["questions"].find(
            {"$or": [{"deletedAt": None}, {"deletedAt": {"$exists": False}}]},
            {"title": 1, "statement": 1, "options": 1, "olympiad": 1},
        )
        for q in cursor:
            opts = " ".join(o.get("text", "") for o in q.get("options", []))
            full = f"{q.get('title', '')}\n{q.get('statement', '')}\n{opts}".strip()
            norm = normalize_for_audit(full)
            docs.append(
                {
                    "id": f"mongo:{q['_id']}",
                    "source": "author_mongo",
                    "olympiad": q.get("olympiad", "unknown"),
                    "text": full,
                    "norm": norm,
                    "ngrams_v": extract_ngrams(norm, verbatim_n, filter_whitelist=True),
                    "content4": extract_content_ngrams(norm, 4),
                }
            )
    finally:
        client.close()
    return docs


def run_global_audit(batch_path: Path, extra_staging_paths: list[Path] | None = None) -> dict[str, Any]:
    thresholds = json.loads(THRESHOLDS_PATH.read_text(encoding="utf-8"))
    off_th = thresholds["official_thresholds"]
    aut_th = thresholds["author_dedup_thresholds"]
    verbatim_n = int(off_th.get("ngram_verbatim_n", 5))
    off_verbatim_max = int(off_th.get("ngram_verbatim_exact_matches_max", 0))
    aut_verbatim_max = int(aut_th.get("ngram_verbatim_exact_matches_max", 1))

    raw_items = json.loads(batch_path.read_text(encoding="utf-8"))
    candidates = [StagedCandidate.model_validate(item) for item in raw_items]

    official_docs = load_official_corpus(verbatim_n=verbatim_n)
    author_docs = load_mongo_author_questions(verbatim_n=verbatim_n)

    for extra in extra_staging_paths or []:
        if extra.resolve() == batch_path.resolve() or not extra.exists():
            continue
        for item in json.loads(extra.read_text(encoding="utf-8")):
            c = StagedCandidate.model_validate(item)
            full = candidate_full_text(c)
            norm = normalize_for_audit(full)
            author_docs.append(
                {
                    "id": f"staging:{c.candidateId}",
                    "source": "author_staging",
                    "olympiad": c.question.olympiad,
                    "text": full,
                    "norm": norm,
                    "ngrams_v": extract_ngrams(norm, verbatim_n, filter_whitelist=True),
                    "content4": extract_content_ngrams(norm, 4),
                }
            )

    cand_norms = [normalize_for_audit(candidate_full_text(c)) for c in candidates]
    cand_ngv = [extract_ngrams(n, verbatim_n, filter_whitelist=True) for n in cand_norms]
    cand_c4 = [extract_content_ngrams(n, 4) for n in cand_norms]

    all_ref_docs = official_docs + author_docs
    all_ref_norms = [d["norm"] for d in all_ref_docs]
    n_off = len(official_docs)

    word_vec = TfidfVectorizer(ngram_range=(1, 2), min_df=1, sublinear_tf=True)
    char_vec = TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5), min_df=1, sublinear_tf=True)

    combined_texts = all_ref_norms + cand_norms
    word_matrix = word_vec.fit_transform(combined_texts)
    char_matrix = char_vec.fit_transform(combined_texts)

    ref_word_mat = word_matrix[: len(all_ref_docs)]
    cand_word_mat = word_matrix[len(all_ref_docs) :]
    ref_char_mat = char_matrix[: len(all_ref_docs)]
    cand_char_mat = char_matrix[len(all_ref_docs) :]

    sim_word_ref = linear_kernel(cand_word_mat, ref_word_mat)
    sim_char_ref = linear_kernel(cand_char_mat, ref_char_mat)

    sim_word_intra = linear_kernel(cand_word_mat, cand_word_mat)
    sim_char_intra = linear_kernel(cand_char_mat, cand_char_mat)

    audit_results: list[AuditResult] = []
    updated_items: list[dict[str, Any]] = []
    blocked_count = 0
    passed_count = 0

    for idx, cand in enumerate(candidates):
        cnorm = cand_norms[idx]
        cngv = cand_ngv[idx]
        cc4 = cand_c4[idx]
        collisions: list[CollisionDetail] = []

        # --- 1. Varredura contra TODOS os oficiais (n_off docs) ---
        off_w_scores = sim_word_ref[idx, :n_off] if n_off > 0 else np.array([])
        off_c_scores = sim_char_ref[idx, :n_off] if n_off > 0 else np.array([])

        max_off_w = float(off_w_scores.max()) if n_off > 0 else 0.0
        max_off_c = float(off_c_scores.max()) if n_off > 0 else 0.0
        best_off_idx = int(np.argmax(off_w_scores)) if n_off > 0 else -1
        closest_off_id = official_docs[best_off_idx]["id"] if best_off_idx >= 0 else ""

        top_off_indices = set()
        if n_off > 0:
            top_off_indices.update(np.argsort(off_w_scores)[-25:].tolist())
            top_off_indices.update(np.argsort(off_c_scores)[-25:].tolist())

        max_off_5g = 0
        max_off_5g_jac = 0.0
        max_off_partial = 0.0
        max_off_tset = 0.0

        # Checagem literal (5-grams filtrados por whitelist mínima + 4-grams de conteúdo)
        for j, odoc in enumerate(official_docs):
            matched_v = (cngv & odoc["ngrams_v"]) if (cngv and odoc["ngrams_v"]) else set()
            inter_v = len(matched_v)
            inter_c4 = len(cc4 & odoc["content4"]) if (cc4 and odoc["content4"]) else 0
            inter_total = max(inter_v, inter_c4)
            if inter_total > 0:
                top_off_indices.add(j)
                jac = inter_v / max(1, len(cngv | odoc["ngrams_v"])) if inter_v > 0 else (
                    inter_c4 / max(1, len(cc4 | odoc["content4"]))
                )
                if inter_total > max_off_5g:
                    max_off_5g = inter_total
                if jac > max_off_5g_jac:
                    max_off_5g_jac = jac
                if inter_v > off_verbatim_max:
                    sample_grams = "; ".join(" ".join(g) for g in sorted(matched_v)[:3])
                    collisions.append(
                        CollisionDetail(
                            collisionId=odoc["id"],
                            source=odoc["source"],
                            olympiad=odoc["olympiad"],
                            metric=f"official_{verbatim_n}gram_verbatim",
                            score=float(inter_v),
                            threshold=float(off_verbatim_max),
                            snippet=f"[{sample_grams}] | {odoc['text'][:140]}",
                        )
                    )
                if inter_c4 > off_th["ngram_5_exact_matches_max"]:
                    collisions.append(
                        CollisionDetail(
                            collisionId=odoc["id"],
                            source=odoc["source"],
                            olympiad=odoc["olympiad"],
                            metric="official_content_4gram",
                            score=float(inter_c4),
                            threshold=float(off_th["ngram_5_exact_matches_max"]),
                            snippet=odoc["text"][:180],
                        )
                    )

        for j in top_off_indices:
            odoc = official_docs[j]
            w_score = float(off_w_scores[j])
            c_score = float(off_c_scores[j])
            is_full_pdf = odoc["source"] == "official_pdf"
            len_ratio = min(len(cnorm), len(odoc["norm"])) / max(1, max(len(cnorm), len(odoc["norm"])))
            comparable_len = len_ratio >= 0.35 and len(odoc["norm"]) >= off_th["min_chars_for_partial_ratio"]

            tset = float(fuzz.token_set_ratio(cnorm, odoc["norm"])) if comparable_len else 0.0
            if tset > max_off_tset:
                max_off_tset = tset

            use_partial = is_full_pdf and len(odoc["norm"]) >= off_th["min_chars_for_partial_ratio"]
            partial = float(fuzz.partial_ratio(cnorm, odoc["norm"])) if use_partial else 0.0
            if partial > max_off_partial:
                max_off_partial = partial

            char_limit = float(off_th["char_tfidf_cosine_max"]) if is_full_pdf else 0.58
            if w_score >= off_th["word_tfidf_cosine_max"]:
                collisions.append(
                    CollisionDetail(
                        collisionId=odoc["id"],
                        source=odoc["source"],
                        olympiad=odoc["olympiad"],
                        metric="official_word_tfidf_cosine",
                        score=round(w_score, 4),
                        threshold=float(off_th["word_tfidf_cosine_max"]),
                        snippet=odoc["text"][:180],
                    )
                )
            if c_score >= char_limit:
                collisions.append(
                    CollisionDetail(
                        collisionId=odoc["id"],
                        source=odoc["source"],
                        olympiad=odoc["olympiad"],
                        metric="official_char_tfidf_cosine",
                        score=round(c_score, 4),
                        threshold=char_limit,
                        snippet=odoc["text"][:180],
                    )
                )
            if use_partial and partial >= off_th["rapidfuzz_partial_ratio_max"]:
                collisions.append(
                    CollisionDetail(
                        collisionId=odoc["id"],
                        source=odoc["source"],
                        olympiad=odoc["olympiad"],
                        metric="official_rapidfuzz_partial",
                        score=round(partial, 2),
                        threshold=float(off_th["rapidfuzz_partial_ratio_max"]),
                        snippet=odoc["text"][:180],
                    )
                )
            if comparable_len and tset >= off_th["rapidfuzz_token_set_ratio_max"]:
                collisions.append(
                    CollisionDetail(
                        collisionId=odoc["id"],
                        source=odoc["source"],
                        olympiad=odoc["olympiad"],
                        metric="official_rapidfuzz_token_set",
                        score=round(tset, 2),
                        threshold=float(off_th["rapidfuzz_token_set_ratio_max"]),
                        snippet=odoc["text"][:180],
                    )
                )

        # --- 2. Varredura contra TODAS as autorais (MongoDB + outros staging + intra-lote) ---
        max_aut_w = 0.0
        max_aut_c = 0.0
        max_aut_5g = 0
        max_aut_tset = 0.0
        closest_aut_id = ""

        for k, adoc in enumerate(author_docs):
            ref_idx = n_off + k
            w_score = float(sim_word_ref[idx, ref_idx])
            c_score = float(sim_char_ref[idx, ref_idx])
            matched_v = (cngv & adoc["ngrams_v"]) if (cngv and adoc["ngrams_v"]) else set()
            inter_v = len(matched_v)
            inter_c4 = len(cc4 & adoc["content4"]) if (cc4 and adoc["content4"]) else 0
            inter = max(inter_v, inter_c4)
            tset = float(fuzz.token_set_ratio(cnorm, adoc["norm"]))

            if w_score > max_aut_w:
                max_aut_w = w_score
                closest_aut_id = adoc["id"]
            if c_score > max_aut_c:
                max_aut_c = c_score
            if inter > max_aut_5g:
                max_aut_5g = inter
            if tset > max_aut_tset:
                max_aut_tset = tset

            if w_score >= aut_th["word_tfidf_cosine_max"]:
                collisions.append(
                    CollisionDetail(
                        collisionId=adoc["id"],
                        source=adoc["source"],
                        olympiad=adoc["olympiad"],
                        metric="author_word_tfidf_cosine",
                        score=round(w_score, 4),
                        threshold=float(aut_th["word_tfidf_cosine_max"]),
                        snippet=adoc["text"][:180],
                    )
                )
            if c_score >= aut_th["char_tfidf_cosine_max"]:
                collisions.append(
                    CollisionDetail(
                        collisionId=adoc["id"],
                        source=adoc["source"],
                        olympiad=adoc["olympiad"],
                        metric="author_char_tfidf_cosine",
                        score=round(c_score, 4),
                        threshold=float(aut_th["char_tfidf_cosine_max"]),
                        snippet=adoc["text"][:180],
                    )
                )
            if inter_v > aut_verbatim_max:
                sample_grams = "; ".join(" ".join(g) for g in sorted(matched_v)[:3])
                collisions.append(
                    CollisionDetail(
                        collisionId=adoc["id"],
                        source=adoc["source"],
                        olympiad=adoc["olympiad"],
                        metric=f"author_{verbatim_n}gram_verbatim",
                        score=float(inter_v),
                        threshold=float(aut_verbatim_max),
                        snippet=f"[{sample_grams}] | {adoc['text'][:140]}",
                    )
                )
            if inter_c4 > aut_th["ngram_5_exact_matches_max"]:
                collisions.append(
                    CollisionDetail(
                        collisionId=adoc["id"],
                        source=adoc["source"],
                        olympiad=adoc["olympiad"],
                        metric="author_ngram_overlap",
                        score=float(inter_c4),
                        threshold=float(aut_th["ngram_5_exact_matches_max"]),
                        snippet=adoc["text"][:180],
                    )
                )
            if tset >= aut_th["rapidfuzz_token_set_ratio_max"]:
                collisions.append(
                    CollisionDetail(
                        collisionId=adoc["id"],
                        source=adoc["source"],
                        olympiad=adoc["olympiad"],
                        metric="author_rapidfuzz_token_set",
                        score=round(tset, 2),
                        threshold=float(aut_th["rapidfuzz_token_set_ratio_max"]),
                        snippet=adoc["text"][:180],
                    )
                )

        for j, other in enumerate(candidates):
            if j == idx:
                continue
            w_score = float(sim_word_intra[idx, j])
            c_score = float(sim_char_intra[idx, j])
            matched_v = (cngv & cand_ngv[j]) if (cngv and cand_ngv[j]) else set()
            inter_v = len(matched_v)
            inter_c4 = len(cc4 & cand_c4[j]) if (cc4 and cand_c4[j]) else 0
            inter = max(inter_v, inter_c4)
            tset = float(fuzz.token_set_ratio(cnorm, cand_norms[j]))
            other_id = f"staging:{other.candidateId}"

            if w_score > max_aut_w:
                max_aut_w = w_score
                closest_aut_id = other_id
            if c_score > max_aut_c:
                max_aut_c = c_score
            if inter > max_aut_5g:
                max_aut_5g = inter
            if tset > max_aut_tset:
                max_aut_tset = tset

            if w_score >= aut_th["word_tfidf_cosine_max"]:
                collisions.append(
                    CollisionDetail(
                        collisionId=other_id,
                        source="author_staging",
                        olympiad=other.question.olympiad,
                        metric="intra_batch_word_tfidf_cosine",
                        score=round(w_score, 4),
                        threshold=float(aut_th["word_tfidf_cosine_max"]),
                        snippet=other.question.title,
                    )
                )
            if c_score >= aut_th["char_tfidf_cosine_max"]:
                collisions.append(
                    CollisionDetail(
                        collisionId=other_id,
                        source="author_staging",
                        olympiad=other.question.olympiad,
                        metric="intra_batch_char_tfidf_cosine",
                        score=round(c_score, 4),
                        threshold=float(aut_th["char_tfidf_cosine_max"]),
                        snippet=other.question.title,
                    )
                )
            if inter_v > aut_verbatim_max:
                sample_grams = "; ".join(" ".join(g) for g in sorted(matched_v)[:3])
                collisions.append(
                    CollisionDetail(
                        collisionId=other_id,
                        source="author_staging",
                        olympiad=other.question.olympiad,
                        metric=f"intra_batch_{verbatim_n}gram_verbatim",
                        score=float(inter_v),
                        threshold=float(aut_verbatim_max),
                        snippet=f"[{sample_grams}] | {other.question.title}",
                    )
                )
            if inter_c4 > aut_th["ngram_5_exact_matches_max"]:
                collisions.append(
                    CollisionDetail(
                        collisionId=other_id,
                        source="author_staging",
                        olympiad=other.question.olympiad,
                        metric="intra_batch_ngram_overlap",
                        score=float(inter_c4),
                        threshold=float(aut_th["ngram_5_exact_matches_max"]),
                        snippet=other.question.title,
                    )
                )
            if tset >= aut_th["rapidfuzz_token_set_ratio_max"]:
                collisions.append(
                    CollisionDetail(
                        collisionId=other_id,
                        source="author_staging",
                        olympiad=other.question.olympiad,
                        metric="intra_batch_rapidfuzz_token_set",
                        score=round(tset, 2),
                        threshold=float(aut_th["rapidfuzz_token_set_ratio_max"]),
                        snippet=other.question.title,
                    )
                )

        passed = len(collisions) == 0
        if passed:
            passed_count += 1
        else:
            blocked_count += 1

        res = AuditResult(
            candidateId=cand.candidateId,
            officialRefId=cand.officialRefId,
            olympiad=cand.question.olympiad,
            passed=passed,
            maxOfficialWordCosine=round(max_off_w, 4),
            maxOfficialCharCosine=round(max_off_c, 4),
            maxOfficial5GramMatches=max_off_5g,
            maxOfficial5GramJaccard=round(max_off_5g_jac, 4),
            maxOfficialPartialRatio=round(max_off_partial, 2),
            maxOfficialTokenSetRatio=round(max_off_tset, 2),
            closestOfficialId=closest_off_id,
            maxAuthorWordCosine=round(max_aut_w, 4),
            maxAuthorCharCosine=round(max_aut_c, 4),
            maxAuthor5GramMatches=max_aut_5g,
            maxAuthorTokenSetRatio=round(max_aut_tset, 2),
            closestAuthorId=closest_aut_id,
            collisions=collisions,
            checkedOfficialDocs=n_off,
            checkedAuthorDocs=len(author_docs) + max(0, len(candidates) - 1),
        )
        audit_results.append(res)
        cand.auditStatus = "passed" if passed else "blocked"
        cand.auditResult = res
        updated_items.append(cand.model_dump())

    batch_path.write_text(
        json.dumps(updated_items, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    AUDIT_REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    report_path = AUDIT_REPORTS_DIR / f"audit_{batch_path.stem}.json"
    summary = {
        "batchPath": str(batch_path),
        "reportPath": str(report_path),
        "thresholdsVersion": thresholds.get("version", "1.1.0"),
        "checkedOfficialDocs": n_off,
        "checkedMongoAuthorDocs": len(author_docs),
        "totalCandidates": len(candidates),
        "passed": passed_count,
        "blocked": blocked_count,
        "results": [r.model_dump() for r in audit_results],
    }
    report_path.write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    return summary


def main() -> None:
    parser = argparse.ArgumentParser(description="Estágio 6 — Auditoria Anti-Plágio Global (1-vs-Todas).")
    parser.add_argument("batch_path", type=Path)
    parser.add_argument("--extra-staging", type=Path, nargs="*", default=[])
    args = parser.parse_args()

    summary = run_global_audit(args.batch_path, args.extra_staging)
    print(
        json.dumps(
            {k: v for k, v in summary.items() if k != "results"},
            ensure_ascii=False,
            indent=2,
        )
    )
    if summary["blocked"] > 0:
        for r in summary["results"]:
            if not r["passed"]:
                print(
                    f"[BLOCKED] {r['candidateId']} -> {len(r['collisions'])} colisões: "
                    + ", ".join(
                        f"{c['metric']}={c['score']} vs {c['collisionId']} ({c['snippet'][:60]})"
                        for c in r["collisions"][:3]
                    )
                )
        sys.exit(1)


if __name__ == "__main__":
    main()
