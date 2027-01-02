"""Orquestrador unificado de lote para a Fase 2 da esteira PreparOlímpia.

Executa em sequência estrita:
  1. Estágio 2 — Verificação da Barreira Sala Limpa nas Fichas Abstratas
  2. Estágio 4 — Prova Python + Pydantic + Zod + KaTeX + Balanceamento A–E
  3. Estágio 5 — QA Visual de SVGs em Playwright/Chromium + renderização PNG
  4. Estágio 6 — Auditoria Anti-Plágio Global 1-vs-Todas (v1.1 reapertada)
  5. Estágio 7 — Persistência no MongoDB com `published: true` (somente se `--publish --confirm-write` e 100% aprovado)
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

PIPELINE_ROOT = Path(__file__).resolve().parent
REPO_ROOT = PIPELINE_ROOT.parents[1]
WORK_DIR = REPO_ROOT / ".pipeline-work"


def run_step(title: str, cmd: list[str]) -> None:
    print(f"\n=== {title} ===", flush=True)
    proc = subprocess.run(cmd, cwd=str(REPO_ROOT))
    if proc.returncode != 0:
        raise SystemExit(f"[FALHA] Etapa '{title}' encerrou com código {proc.returncode}.")


def main() -> None:
    parser = argparse.ArgumentParser(description="Executa todos os gates de um lote e opcionalmente promove para produção.")
    parser.add_argument("batch_id", type=str, help="Identificador do lote (ex.: cactus_b1).")
    parser.add_argument("--publish", action="store_true", help="Publica com published=true na persistência.")
    parser.add_argument("--confirm-write", action="store_true", help="Confirma gravação real no MongoDB.")
    args = parser.parse_args()

    py = sys.executable
    cards_path = WORK_DIR / "02_abstract_cards" / f"{args.batch_id}_cards.json"
    staging_dir = WORK_DIR / "03_staging_candidates" / args.batch_id
    batch_path = staging_dir / f"{args.batch_id}.json"
    figures_dir = staging_dir / "figures"
    previews_dir = staging_dir / "previews"

    run_step(
        f"[{args.batch_id}] Estágio 2 — Sala Limpa (Fichas Abstratas)",
        [py, str(PIPELINE_ROOT / "stage2_abstract" / "check_clean_room.py"), str(cards_path)],
    )
    run_step(
        f"[{args.batch_id}] Estágio 4 — Prova Python + Zod + KaTeX + Balanceamento A–E",
        [py, str(PIPELINE_ROOT / "stage4_verify" / "verify_batch.py"), str(batch_path)],
    )
    run_step(
        f"[{args.batch_id}] Estágio 5 — Playwright Visual QA (SVGs)",
        [
            "node",
            str(PIPELINE_ROOT / "stage5_figures" / "visual_qa.mjs"),
            str(figures_dir),
            str(previews_dir),
            str(batch_path),
        ],
    )
    run_step(
        f"[{args.batch_id}] Estágio 6 — Auditoria Anti-Plágio Global 1-vs-Todas",
        [py, str(PIPELINE_ROOT / "stage6_audit" / "global_audit.py"), str(batch_path)],
    )

    if args.confirm_write:
        persist_cmd = [
            py,
            str(PIPELINE_ROOT / "stage7_persist" / "persist_batch.py"),
            str(batch_path),
            "--staging-figures-dir",
            str(figures_dir),
            "--confirm-write",
        ]
        if args.publish:
            persist_cmd.append("--publish")
        run_step(f"[{args.batch_id}] Estágio 7 — Persistência MongoDB (published={args.publish})", persist_cmd)
        run_step(f"[{args.batch_id}] Placar Atualizado do Checkpoint", [py, str(PIPELINE_ROOT / "pipeline_status.py")])
    else:
        print(json.dumps({"batchId": args.batch_id, "allGatesPassed": True, "persisted": False}, indent=2))


if __name__ == "__main__":
    main()
