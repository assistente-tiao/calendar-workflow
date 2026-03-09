from __future__ import annotations

from collections.abc import Iterable
from datetime import timedelta

from calendar_workflow.models import CalendarEvent, Conflict


def detect_conflicts(events: Iterable[CalendarEvent]) -> list[Conflict]:
    ordered = sorted(events, key=lambda item: (item.start_at, item.end_at, item.title))
    conflicts: list[Conflict] = []
    for previous, current in zip(ordered, ordered[1:], strict=False):
        if current.start_at < previous.end_at:
            conflicts.append(
                Conflict(
                    kind="overlap",
                    summary=(
                        f"Conflito entre '{previous.title}' e '{current.title}'"
                    ),
                    events=(previous, current),
                )
            )
            continue
        gap = current.start_at - previous.end_at
        if gap <= timedelta(minutes=30):
            conflicts.append(
                Conflict(
                    kind="tight_gap",
                    summary=(
                        f"Janela apertada entre '{previous.title}' e '{current.title}'"
                    ),
                    events=(previous, current),
                )
            )
    return conflicts
