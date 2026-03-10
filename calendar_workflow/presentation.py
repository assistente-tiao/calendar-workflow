from __future__ import annotations

from collections.abc import Iterable

from calendar_workflow.models import CalendarEvent, CalendarSource


def is_busy_placeholder(event: CalendarEvent) -> bool:
    return event.source is CalendarSource.CORA and event.title.strip().casefold() == 'busy'


def visible_for_briefing(events: Iterable[CalendarEvent]) -> list[CalendarEvent]:
    return [event for event in events if not is_busy_placeholder(event)]


def busy_count(events: Iterable[CalendarEvent]) -> int:
    return sum(1 for event in events if is_busy_placeholder(event))
