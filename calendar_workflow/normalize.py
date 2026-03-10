from __future__ import annotations

from collections.abc import Iterable
from datetime import date, datetime, timedelta

from calendar_workflow.models import CalendarEvent


def unique_events(events: Iterable[CalendarEvent]) -> list[CalendarEvent]:
    seen: set[tuple[str, datetime, datetime, str]] = set()
    deduped: list[CalendarEvent] = []
    for event in events:
        key = (event.title.casefold(), event.start_at, event.end_at, event.source.value)
        if key in seen:
            continue
        seen.add(key)
        deduped.append(event)
    return sorted(deduped, key=lambda item: (item.start_at, item.end_at, item.title))


def events_for_day(events: Iterable[CalendarEvent], target_day: date) -> list[CalendarEvent]:
    return [event for event in events if event.start_at.date() == target_day]


def events_for_next_days(
    events: Iterable[CalendarEvent],
    now: datetime,
    days: int,
) -> list[CalendarEvent]:
    end = now + timedelta(days=days)
    return [event for event in events if now <= event.start_at <= end]
