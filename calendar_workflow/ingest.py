from __future__ import annotations

from collections.abc import Iterable
from datetime import date, datetime, time
from zoneinfo import ZoneInfo

import httpx
from icalendar import Calendar

from calendar_workflow.config import CalendarConfig
from calendar_workflow.models import CalendarEvent, CalendarSource


class CalendarIngestError(RuntimeError):
    pass


def _to_datetime(value: object, timezone_name: str) -> tuple[datetime, bool]:
    zone = ZoneInfo(timezone_name)
    if isinstance(value, datetime):
        if value.tzinfo is None:
            return value.replace(tzinfo=zone), False
        return value.astimezone(zone), False
    if isinstance(value, date):
        return datetime.combine(value, time.min, tzinfo=zone), True
    raise CalendarIngestError(f"unsupported datetime value: {value!r}")


def fetch_calendar(url: str) -> bytes:
    normalized_url = url.replace("webcal://", "https://", 1)
    response = httpx.get(normalized_url, timeout=30.0, follow_redirects=True)
    response.raise_for_status()
    return response.content


def parse_ics(content: bytes, source: CalendarSource, timezone_name: str) -> list[CalendarEvent]:
    calendar = Calendar.from_ical(content)
    events: list[CalendarEvent] = []
    for component in calendar.walk(name="VEVENT"):
        uid = str(component.get("uid", ""))
        summary = str(component.get("summary", "Sem título"))
        dtstart = component.decoded("dtstart")
        dtend = component.decoded("dtend", None)
        start_at, all_day = _to_datetime(dtstart, timezone_name)
        if dtend is None:
            end_at = start_at
        else:
            end_at, _ = _to_datetime(dtend, timezone_name)
        location = component.get("location")
        description = component.get("description")
        categories = component.get("categories")
        raw_category = str(categories) if categories else None
        events.append(
            CalendarEvent(
                source=source,
                external_id=uid or f"{source.value}:{summary}:{start_at.isoformat()}",
                title=summary,
                start_at=start_at,
                end_at=end_at,
                all_day=all_day,
                location=str(location) if location else None,
                description=str(description) if description else None,
                raw_category=raw_category,
            )
        )
    return sorted(events, key=lambda item: (item.start_at, item.end_at, item.title))


def load_all_sources(config: CalendarConfig) -> list[CalendarEvent]:
    sources: tuple[tuple[CalendarSource, str], ...] = (
        (CalendarSource.OUTLOOK, config.outlook_ics_url),
        (CalendarSource.CORA, config.cora_ics_url),
        (CalendarSource.ICLOUD_FAMILY, config.icloud_family_url),
    )
    merged: list[CalendarEvent] = []
    for source, url in sources:
        content = fetch_calendar(url)
        merged.extend(parse_ics(content, source=source, timezone_name=config.timezone))
    return sorted(merged, key=lambda item: (item.start_at, item.end_at, item.title))


def source_counts(events: Iterable[CalendarEvent]) -> dict[CalendarSource, int]:
    counts: dict[CalendarSource, int] = {
        CalendarSource.OUTLOOK: 0,
        CalendarSource.CORA: 0,
        CalendarSource.ICLOUD_FAMILY: 0,
    }
    for event in events:
        counts[event.source] += 1
    return counts
