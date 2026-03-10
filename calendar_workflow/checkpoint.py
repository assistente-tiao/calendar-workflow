from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path
from typing import Any
from zoneinfo import ZoneInfo

from calendar_workflow.config import load_config

CHECKPOINT_PATH = Path('/root/.openclaw/workspace/calendar_workflow_status.json')


def write_checkpoint(stage: str, details: dict[str, Any] | None = None) -> None:
    config = load_config()
    zone = ZoneInfo(config.timezone)
    payload = {
        'stage': stage,
        'updated_at': datetime.now(tz=zone).isoformat(),
        'details': details or {},
    }
    CHECKPOINT_PATH.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding='utf-8')


def read_checkpoint() -> dict[str, Any] | None:
    if not CHECKPOINT_PATH.exists():
        return None
    return json.loads(CHECKPOINT_PATH.read_text(encoding='utf-8'))
