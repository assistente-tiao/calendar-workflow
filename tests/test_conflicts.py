from datetime import datetime
from zoneinfo import ZoneInfo

from calendar_workflow.conflicts import detect_conflicts
from calendar_workflow.models import CalendarEvent, CalendarSource

TZ = ZoneInfo("America/Sao_Paulo")


def _event(
    title: str,
    start_hour: int,
    start_minute: int,
    end_hour: int,
    end_minute: int,
) -> CalendarEvent:
    return CalendarEvent(
        source=CalendarSource.OUTLOOK,
        external_id=title,
        title=title,
        start_at=datetime(2026, 3, 10, start_hour, start_minute, tzinfo=TZ),
        end_at=datetime(2026, 3, 10, end_hour, end_minute, tzinfo=TZ),
    )


def test_detect_overlap_conflict() -> None:
    conflicts = detect_conflicts([
        _event("A", 9, 0, 10, 0),
        _event("B", 9, 30, 10, 30),
    ])
    assert conflicts[0].kind == "overlap"


def test_detect_tight_gap_conflict() -> None:
    conflicts = detect_conflicts([
        _event("A", 9, 0, 10, 0),
        _event("B", 10, 10, 11, 0),
    ])
    assert conflicts[0].kind == "tight_gap"
