from __future__ import annotations

from datetime import datetime
from zoneinfo import ZoneInfo

from calendar_workflow.config import load_config
from calendar_workflow.ingest import load_all_sources
from calendar_workflow.normalize import unique_events
from calendar_workflow.summary import render_briefing


def generate_briefing(now: datetime | None = None) -> str:
    config = load_config()
    zone = ZoneInfo(config.timezone)
    current_time = now or datetime.now(tz=zone)
    events = unique_events(load_all_sources(config))
    return render_briefing(events=events, now=current_time.astimezone(zone))
