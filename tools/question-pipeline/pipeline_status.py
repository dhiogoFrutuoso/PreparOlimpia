"""Inspeção rápida do progresso global do checkpoint por olimpíada."""

from __future__ import annotations

import json
import sys
from pathlib import Path

PIPELINE_ROOT = Path(__file__).resolve().parents[1]
if str(PIPELINE_ROOT) not in sys.path:
    sys.path.insert(0, str(PIPELINE_ROOT))

from common.checkpoint import CheckpointManager

if __name__ == "__main__":
    ckpt = CheckpointManager()
    print(json.dumps(ckpt.summary(), ensure_ascii=False, indent=2))
