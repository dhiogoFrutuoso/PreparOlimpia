"""Gerenciador de checkpoint e fila global para todas as 7 olimpíadas.

Garante retomada idempotente em lotes, rastreia o estado de cada um dos 4.259
slots oficiais sem duplicar itens concluídos e evita reuso de contextos bloqueados.
"""

from __future__ import annotations

import json
import os
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Optional

REPO_ROOT = Path(__file__).resolve().parents[3]
WORK_DIR = REPO_ROOT / ".pipeline-work"
CHECKPOINT_PATH = WORK_DIR / "checkpoint.json"


def build_official_ref_id(tag: dict[str, Any]) -> str:
    return (
        f"{tag['olympiad']}:{tag['year']}:{tag.get('phase', 'Fase Única')}:"
        f"{tag['level']}:Q{int(tag['questionNumber']):02d}"
    )


def infer_target_type(olympiad: str, phase: str) -> str:
    phase_low = (phase or "").lower()
    if olympiad in ("canguru", "mandacaru", "cactus", "oba"):
        return "multipla_escolha"
    if olympiad == "obmep":
        return "dissertativa" if "2ª fase" in phase_low else "multipla_escolha"
    if olympiad == "omif":
        return "dissertativa" if "2ª fase" in phase_low else "multipla_escolha"
    if olympiad == "obm":
        return "multipla_escolha" if "1ª fase" in phase_low else "dissertativa"
    return "multipla_escolha"


def normalize_target_level(olympiad: str, raw_level: str, index_hint: int = 0) -> str:
    """Normaliza níveis históricos agregados (OBM 'Geral', Cactus 'Nível 1 e 2')
    preservando os nomes oficiais de cada olimpíada."""
    level = (raw_level or "").strip()
    if olympiad == "obm" and level == "Geral":
        cycle = ("Nível 1", "Nível 2", "Nível 3")
        return cycle[index_hint % 3]
    if olympiad == "cactus" and level == "Nível 1 e 2":
        return "Nível 1" if index_hint % 2 == 0 else "Nível 2"
    return level


class CheckpointManager:
    def __init__(self, path: Path = CHECKPOINT_PATH) -> None:
        self.path = path
        self.data: dict[str, Any] = {
            "version": "1.0.0",
            "createdAt": datetime.now(timezone.utc).isoformat(),
            "updatedAt": datetime.now(timezone.utc).isoformat(),
            "items": {},
            "batches": {},
            "usedContexts": [],
        }
        if self.path.exists():
            self.load()

    def load(self) -> None:
        with self.path.open("r", encoding="utf-8") as fh:
            self.data = json.load(fh)

    def save(self) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.data["updatedAt"] = datetime.now(timezone.utc).isoformat()
        tmp_path = self.path.with_suffix(".json.tmp")
        with tmp_path.open("w", encoding="utf-8") as fh:
            json.dump(self.data, fh, ensure_ascii=False, indent=2)
        os.replace(tmp_path, self.path)

    def sync_from_official_tags(self, tags: list[dict[str, Any]]) -> dict[str, int]:
        """Popula a fila com todos os 4.259 itens oficiais preservando progresso já salvo."""
        items = self.data.setdefault("items", {})
        added = 0
        existing = 0
        obm_geral_idx = 0
        cactus_mix_idx = 0

        for tag in tags:
            ref_id = build_official_ref_id(tag)
            if ref_id in items:
                existing += 1
                continue

            olympiad = tag["olympiad"]
            raw_level = tag["level"]
            hint_idx = 0
            if olympiad == "obm" and raw_level == "Geral":
                hint_idx = obm_geral_idx
                obm_geral_idx += 1
            elif olympiad == "cactus" and raw_level == "Nível 1 e 2":
                hint_idx = cactus_mix_idx
                cactus_mix_idx += 1

            items[ref_id] = {
                "officialRefId": ref_id,
                "examTagMongoId": str(tag.get("_id", "")),
                "olympiad": olympiad,
                "area": tag.get("area") or "matematica",
                "year": int(tag["year"]),
                "phase": tag.get("phase", "Fase Única"),
                "officialLevel": raw_level,
                "targetLevel": normalize_target_level(olympiad, raw_level, hint_idx),
                "targetType": infer_target_type(olympiad, tag.get("phase", "")),
                "questionNumber": int(tag["questionNumber"]),
                "topic": tag["topic"],
                "subtopics": tag.get("subtopics", []),
                "difficulty": tag.get("difficulty", "medio"),
                "examPdfUrl": tag.get("examPdfUrl", ""),
                "status": "pending",
                "batchId": None,
                "candidateId": None,
                "questionObjectId": None,
                "collisionHistory": [],
                "updatedAt": datetime.now(timezone.utc).isoformat(),
            }
            added += 1

        self.save()
        return {"added": added, "existing": existing, "total": len(items)}

    def update_item(
        self,
        official_ref_id: str,
        *,
        status: str,
        batch_id: Optional[str] = None,
        candidate_id: Optional[str] = None,
        question_object_id: Optional[str] = None,
        collisions: Optional[list[dict[str, Any]]] = None,
    ) -> None:
        item = self.data["items"][official_ref_id]
        item["status"] = status
        if batch_id is not None:
            item["batchId"] = batch_id
        if candidate_id is not None:
            item["candidateId"] = candidate_id
        if question_object_id is not None:
            item["questionObjectId"] = question_object_id
        if collisions:
            item.setdefault("collisionHistory", []).extend(collisions)
        item["updatedAt"] = datetime.now(timezone.utc).isoformat()

    def register_batch(self, batch_id: str, meta: dict[str, Any]) -> None:
        self.data.setdefault("batches", {})[batch_id] = {
            **meta,
            "updatedAt": datetime.now(timezone.utc).isoformat(),
        }

    def mark_context_used(self, scenario: str) -> None:
        used = self.data.setdefault("usedContexts", [])
        if scenario not in used:
            used.append(scenario)

    def next_pending(
        self,
        *,
        olympiad: Optional[str] = None,
        limit: int = 20,
        include_blocked: bool = False,
    ) -> list[dict[str, Any]]:
        allowed = {"pending", "blocked"} if include_blocked else {"pending"}
        out = []
        for entry in self.data["items"].values():
            if entry["status"] not in allowed:
                continue
            if olympiad and entry["olympiad"] != olympiad:
                continue
            out.append(entry)
            if len(out) >= limit:
                break
        return out

    def summary(self) -> dict[str, Any]:
        by_olympiad: dict[str, Counter[str]] = {}
        overall: Counter[str] = Counter()
        for entry in self.data["items"].values():
            oly = entry["olympiad"]
            st = entry["status"]
            by_olympiad.setdefault(oly, Counter())[st] += 1
            overall[st] += 1
        return {
            "totalSlots": len(self.data["items"]),
            "overall": dict(overall),
            "byOlympiad": {k: dict(v) for k, v in sorted(by_olympiad.items())},
            "batches": self.data.get("batches", {}),
        }
