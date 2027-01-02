"""Estágio 2 — Validador da Barreira Sala Limpa para Fichas Abstratas.

Garante que nenhuma Ficha Abstrata em `.pipeline-work/02_abstract_cards/` vaze trechos
literais (4-grams consecutivos) ou alta sobreposição textual com a questão oficial correspondente.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

from rapidfuzz import fuzz

PIPELINE_ROOT = Path(__file__).resolve().parents[1]
if str(PIPELINE_ROOT) not in sys.path:
    sys.path.insert(0, str(PIPELINE_ROOT))

from common.checkpoint import WORK_DIR
from common.schemas import AbstractCard
from stage6_audit.global_audit import extract_ngrams, normalize_for_audit

THRESHOLDS_PATH = PIPELINE_ROOT / "config" / "thresholds.json"
OFFICIAL_CORPUS_PATH = WORK_DIR / "01_official_restricted" / "official_corpus.jsonl"


def verify_abstract_cards(cards_path: Path) -> dict[str, Any]:
    thresholds = json.loads(THRESHOLDS_PATH.read_text(encoding="utf-8"))["abstract_card_leak_thresholds"]

    official_by_id: dict[str, str] = {}
    if OFFICIAL_CORPUS_PATH.exists():
        with OFFICIAL_CORPUS_PATH.open("r", encoding="utf-8") as fh:
            for line in fh:
                if not line.strip():
                    continue
                rec = json.loads(line)
                official_by_id[rec["id"]] = rec.get("text", "")

    raw_cards = json.loads(cards_path.read_text(encoding="utf-8"))
    results = []
    leaks = 0

    for raw in raw_cards:
        card = AbstractCard.model_validate(raw)
        card_text = " ".join(
            [
                card.coreSkill,
                card.mathematicalOrScientificMechanism,
                card.givenStructure,
                card.askedStructure,
                card.inversionDirective,
            ]
        )
        card_norm = normalize_for_audit(card_text)
        off_norm = normalize_for_audit(official_by_id.get(card.officialRefId, ""))

        ng4_overlap = 0
        partial = 0.0
        if off_norm and len(off_norm) >= 40:
            c4 = extract_ngrams(card_norm, 4)
            o4 = extract_ngrams(off_norm, 4)
            ng4_overlap = len(c4 & o4)
            partial = float(fuzz.partial_ratio(card_norm, off_norm))

        ok = (
            ng4_overlap <= thresholds["ngram_4_exact_matches_max"]
            and partial < thresholds["rapidfuzz_partial_ratio_max"]
        )
        if not ok:
            leaks += 1
        results.append(
            {
                "officialRefId": card.officialRefId,
                "ok": ok,
                "ng4Overlap": ng4_overlap,
                "partialRatio": round(partial, 2),
            }
        )

    return {"total": len(results), "leaks": leaks, "allOk": leaks == 0, "results": results}


def main() -> None:
    parser = argparse.ArgumentParser(description="Valida ausência de vazamento nas Fichas Abstratas.")
    parser.add_argument("cards_path", type=Path)
    args = parser.parse_args()
    out = verify_abstract_cards(args.cards_path)
    print(json.dumps(out, ensure_ascii=False, indent=2))
    if not out["allOk"]:
        sys.exit(1)


if __name__ == "__main__":
    main()
