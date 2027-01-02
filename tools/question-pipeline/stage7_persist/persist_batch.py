"""Estágio 7 — Persistência Segura e Idempotente no MongoDB (SOMENTE após aprovação).

- Exige --confirm-write para gravar em produção (por padrão roda em --dry-run).
- Verifica que todas as candidatas passaram nos 3 Gates:
    1. validationStatus == "passed" (Prova Python + Pydantic + Zod + KaTeX)
    2. visualQaStatus in ("passed", "not_applicable")
    3. auditStatus == "passed" (Auditoria Global 1-vs-Todas)
- Copia SVGs aprovados de staging para client/public/figures/<olympiad>/.
- Grava na coleção `questions` preservando EXATAMENTE os campos públicos do schema atual.
- Grava rastreabilidade completa na coleção separada `author_question_audits`.
- Atualiza `.pipeline-work/checkpoint.json` para status `persisted`.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

PIPELINE_ROOT = Path(__file__).resolve().parents[1]
REPO_ROOT = PIPELINE_ROOT.parents[1]
if str(PIPELINE_ROOT) not in sys.path:
    sys.path.insert(0, str(PIPELINE_ROOT))

from common.checkpoint import CheckpointManager
from common.db import get_database, get_mongo_client
from common.schemas import StagedCandidate
from stage4_verify.verify_batch import check_answer_key_balance


def persist_batch(
    batch_path: Path,
    *,
    staging_figures_dir: Path,
    publish: bool = False,
    confirm_write: bool = False,
) -> dict[str, Any]:
    raw_items = json.loads(batch_path.read_text(encoding="utf-8"))
    candidates = [StagedCandidate.model_validate(item) for item in raw_items]

    balance = check_answer_key_balance(candidates)
    if not balance["ok"]:
        raise RuntimeError(
            "Lote bloqueado na trava de balanceamento de gabarito A–E: "
            + " | ".join(balance["issues"])
        )

    eligible: list[StagedCandidate] = []
    rejected: list[dict[str, str]] = []

    for c in candidates:
        if c.validationStatus != "passed":
            rejected.append({"candidateId": c.candidateId, "reason": "validationStatus != passed"})
            continue
        if c.visualQaStatus not in ("passed", "not_applicable"):
            rejected.append({"candidateId": c.candidateId, "reason": f"visualQaStatus={c.visualQaStatus}"})
            continue
        if c.auditStatus != "passed" or not c.auditResult or not c.auditResult.passed:
            rejected.append({"candidateId": c.candidateId, "reason": "auditStatus != passed"})
            continue
        if c.question.figure:
            rel_fig = c.question.figure.url.removeprefix("/figures/")
            src_svg = staging_figures_dir / rel_fig
            if not src_svg.exists():
                rejected.append({"candidateId": c.candidateId, "reason": f"SVG ausente em staging: {src_svg}"})
                continue
        eligible.append(c)

    if not confirm_write:
        return {
            "mode": "dry_run",
            "eligible": len(eligible),
            "rejected": rejected,
            "message": "Dry-run concluído. Nenhum dado gravado no MongoDB. Use --confirm-write após aprovação.",
        }

    client = get_mongo_client()
    inserted = 0
    updated = 0
    figures_copied = 0
    ckpt = CheckpointManager()

    try:
        db = get_database(client)
        admin = db["users"].find_one({"role": "admin"}, {"_id": 1}) or db["users"].find_one({}, {"_id": 1})
        if not admin:
            raise RuntimeError("Nenhum usuário encontrado em `users` para preencher `createdBy`.")
        creator_id = admin["_id"]

        now = datetime.now(timezone.utc)
        for c in eligible:
            # 1. Copia figura aprovada para client/public/figures/
            if c.question.figure:
                rel_fig = c.question.figure.url.removeprefix("/figures/")
                src_svg = staging_figures_dir / rel_fig
                dst_svg = REPO_ROOT / "client" / "public" / "figures" / rel_fig
                dst_svg.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(src_svg, dst_svg)
                figures_copied += 1

            # 2. Documento puro na coleção `questions` (zero campos extras)
            q_doc = c.question.model_dump()
            q_doc["published"] = publish
            q_doc["deletedAt"] = None
            q_doc["updatedAt"] = now

            existing_audit = db["author_question_audits"].find_one({"officialRefId": c.officialRefId})
            if existing_audit and existing_audit.get("questionId"):
                q_id = existing_audit["questionId"]
                db["questions"].update_one({"_id": q_id}, {"$set": q_doc})
                updated += 1
            else:
                q_doc["createdBy"] = creator_id
                q_doc["createdAt"] = now
                res = db["questions"].insert_one(q_doc)
                q_id = res.inserted_id
                inserted += 1

            # 3. Documento irmão de auditoria em coleção separada
            audit_doc = {
                "questionId": q_id,
                "candidateId": c.candidateId,
                "officialRefId": c.officialRefId,
                "batchId": c.batchId,
                "contextDomain": c.contextDomain,
                "contextScenario": c.contextScenario,
                "proofCodeSha256": hashlib.sha256(c.proofCode.encode("utf-8")).hexdigest(),
                "validationStatus": c.validationStatus,
                "validationNotes": c.validationNotes,
                "visualQaStatus": c.visualQaStatus,
                "visualQaNotes": c.visualQaNotes,
                "auditResult": c.auditResult.model_dump() if c.auditResult else None,
                "pipelineVersion": "1.1.0",
                "persistedAt": now,
            }
            db["author_question_audits"].update_one(
                {"officialRefId": c.officialRefId},
                {"$set": audit_doc},
                upsert=True,
            )

            ckpt.update_item(
                c.officialRefId,
                status="persisted",
                batch_id=c.batchId,
                candidate_id=c.candidateId,
                question_object_id=str(q_id),
            )
            ckpt.mark_context_used(c.contextScenario)

        ckpt.save()
    finally:
        client.close()

    return {
        "mode": "production_write",
        "inserted": inserted,
        "updated": updated,
        "figuresCopied": figures_copied,
        "rejected": rejected,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Estágio 7 — Persistência segura no MongoDB.")
    parser.add_argument("batch_path", type=Path)
    parser.add_argument("--staging-figures-dir", type=Path, required=True)
    parser.add_argument("--publish", action="store_true")
    parser.add_argument("--confirm-write", action="store_true")
    args = parser.parse_args()

    out = persist_batch(
        args.batch_path,
        staging_figures_dir=args.staging_figures_dir,
        publish=args.publish,
        confirm_write=args.confirm_write,
    )
    print(json.dumps(out, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
