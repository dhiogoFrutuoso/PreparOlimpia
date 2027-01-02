"""Estágio 4 — Validação Matemática/Científica via Código + Pydantic + Zod + KaTeX + Balanceamento A–E."""

from __future__ import annotations

import argparse
import json
import math
import subprocess
import sys
from collections import Counter
from pathlib import Path
from typing import Any

PIPELINE_ROOT = Path(__file__).resolve().parents[1]
REPO_ROOT = PIPELINE_ROOT.parents[1]
if str(PIPELINE_ROOT) not in sys.path:
    sys.path.insert(0, str(PIPELINE_ROOT))

from common.schemas import StagedCandidate

THRESHOLDS_PATH = PIPELINE_ROOT / "config" / "thresholds.json"
STANDARD_LABELS = ("A", "B", "C", "D", "E")


def check_answer_key_balance(candidates: list[StagedCandidate]) -> dict[str, Any]:
    """Trava obrigatória anti-viés de gabarito (A–E ~20% cada ao longo dos lotes)."""
    cfg = json.loads(THRESHOLDS_PATH.read_text(encoding="utf-8")).get("answer_key_balance", {})
    min_strict = int(cfg.get("min_objective_for_strict_check", 10))
    max_share = float(cfg.get("max_single_letter_share", 0.32))
    allowed_dev = int(cfg.get("allowed_deviation_from_uniform", 1))

    mc_items = [
        c for c in candidates
        if c.question.type == "multipla_escolha"
        and [o.label for o in c.question.options] == list(STANDARD_LABELS)
    ]
    n_obj = len(mc_items)
    counts = Counter(c.question.correctOption for c in mc_items)
    dist = {lbl: int(counts.get(lbl, 0)) for lbl in STANDARD_LABELS}
    pcts = {lbl: round((dist[lbl] / n_obj) * 100, 1) if n_obj > 0 else 0.0 for lbl in STANDARD_LABELS}

    if n_obj == 0:
        return {
            "ok": True,
            "objectiveCount": 0,
            "distribution": dist,
            "percentages": pcts,
            "issues": [],
        }

    issues: list[str] = []
    if n_obj >= min_strict:
        low_target = max(1, (n_obj // 5) - allowed_dev)
        high_target = math.ceil(n_obj / 5) + allowed_dev
        for lbl in STANDARD_LABELS:
            cnt = dist[lbl]
            share = cnt / n_obj
            if cnt < low_target:
                issues.append(
                    f"Alternativa {lbl} sub-representada: {cnt}/{n_obj} ({pcts[lbl]}%, mínimo={low_target})."
                )
            if cnt > high_target or share > max_share:
                issues.append(
                    f"Alternativa {lbl} super-representada: {cnt}/{n_obj} ({pcts[lbl]}%, máximo={high_target} / {int(max_share*100)}%)."
                )
    elif n_obj >= 5:
        high_target = math.ceil(n_obj / 5) + 1
        for lbl in STANDARD_LABELS:
            if dist[lbl] > high_target:
                issues.append(
                    f"Alternativa {lbl} concentrada demais em lote pequeno: {dist[lbl]}/{n_obj} (máximo={high_target})."
                )
        used = sum(1 for lbl in STANDARD_LABELS if dist[lbl] > 0)
        if used < 3:
            issues.append(f"Apenas {used} letras distintas usadas no gabarito de {n_obj} objetivas (mínimo=3).")

    return {
        "ok": len(issues) == 0,
        "objectiveCount": n_obj,
        "distribution": dist,
        "percentages": pcts,
        "issues": issues,
    }


def run_python_proof(candidate: StagedCandidate) -> tuple[bool, list[str]]:
    notes: list[str] = []
    if not candidate.proofCode.strip():
        notes.append("Sem proofCode fornecido (obrigatório para validação determinística).")
        return False, notes

    namespace: dict[str, Any] = {}
    try:
        exec(compile(candidate.proofCode, f"<proof:{candidate.candidateId}>", "exec"), namespace)
    except Exception as exc:
        notes.append(f"Exceção ao executar proofCode: {type(exc).__name__}: {exc}")
        return False, notes

    if "RESULT" not in namespace:
        notes.append("proofCode não definiu a variável RESULT.")
        return False, notes

    computed = str(namespace["RESULT"]).strip()
    expected = candidate.proofExpectedAnswer.strip()
    if expected and computed != expected:
        notes.append(f"Divergência na prova: computed='{computed}' != expected='{expected}'.")
        return False, notes

    q = candidate.question
    if q.type == "multipla_escolha":
        if "CORRECT_LABEL" in namespace:
            lbl = str(namespace["CORRECT_LABEL"]).strip().upper()
            if lbl != q.correctOption:
                notes.append(
                    f"Divergência de alternativa: proof CORRECT_LABEL='{lbl}' != correctOption='{q.correctOption}'."
                )
                return False, notes
        if "OPTIONS_CHECK" in namespace and not bool(namespace["OPTIONS_CHECK"]):
            notes.append("OPTIONS_CHECK retornou False (unicidade/distratores reprovados).")
            return False, notes

    notes.append(f"Prova Python OK (RESULT={computed}).")
    return True, notes


def run_zod_katex_check(batch_path: Path) -> dict[str, Any]:
    tsx_loader = REPO_ROOT / "server" / "node_modules" / "tsx" / "dist" / "loader.mjs"
    script_path = PIPELINE_ROOT / "stage4_verify" / "verify_zod_katex.mjs"
    cmd = [
        "node",
        "--import",
        tsx_loader.as_uri(),
        str(script_path),
        str(batch_path),
    ]
    proc = subprocess.run(
        cmd,
        cwd=str(REPO_ROOT),
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    if not proc.stdout.strip():
        raise RuntimeError(f"verify_zod_katex.mjs falhou sem saída: {proc.stderr}")
    return json.loads(proc.stdout)


def verify_batch_file(batch_path: Path) -> dict[str, Any]:
    raw_items = json.loads(batch_path.read_text(encoding="utf-8"))
    candidates: list[StagedCandidate] = []
    pydantic_errors: dict[str, list[str]] = {}

    for item in raw_items:
        cid = item.get("candidateId", "unknown")
        try:
            cand = StagedCandidate.model_validate(item)
            candidates.append(cand)
        except Exception as exc:
            pydantic_errors[cid] = [f"Pydantic: {exc}"]

    zod_report = run_zod_katex_check(batch_path)
    zod_by_id = {r["candidateId"]: r for r in zod_report["results"]}
    balance_report = check_answer_key_balance(candidates)

    updated_items: list[dict[str, Any]] = []
    passed_count = 0
    failed_count = 0

    for cand in candidates:
        notes: list[str] = []
        ok_proof, proof_notes = run_python_proof(cand)
        notes.extend(proof_notes)

        zod_entry = zod_by_id.get(cand.candidateId, {"ok": False, "errors": ["Ausente no Zod check"]})
        ok_zod = bool(zod_entry["ok"])
        if ok_zod:
            notes.append("Zod (createQuestionSchema) + Sanitizador + KaTeX OK.")
        else:
            notes.extend(zod_entry.get("errors", []))

        all_ok = ok_proof and ok_zod
        cand.validationStatus = "passed" if all_ok else "failed"
        cand.validationNotes = notes
        if all_ok:
            passed_count += 1
        else:
            failed_count += 1
        updated_items.append(cand.model_dump())

    batch_path.write_text(
        json.dumps(updated_items, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    return {
        "batchPath": str(batch_path),
        "total": len(raw_items),
        "passed": passed_count,
        "failed": failed_count + len(pydantic_errors),
        "pydanticErrors": pydantic_errors,
        "zodAllOk": zod_report["allOk"],
        "answerKeyBalance": balance_report,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Estágio 4 — Validação de lote em staging.")
    parser.add_argument("batch_path", type=Path)
    args = parser.parse_args()
    report = verify_batch_file(args.batch_path)
    print(json.dumps(report, ensure_ascii=False, indent=2))
    if report["failed"] > 0 or not report["answerKeyBalance"]["ok"]:
        sys.exit(1)


if __name__ == "__main__":
    main()
