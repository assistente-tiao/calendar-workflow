from datetime import datetime
from zoneinfo import ZoneInfo

from calendar_workflow.models import CalendarEvent, CalendarSource
from calendar_workflow.normalize import unique_events

TZ = ZoneInfo("America/Sao_Paulo")


def test_unique_events_removes_duplicates() -> None:
    event = CalendarEvent(
        source=CalendarSource.OUTLOOK,
        external_id="1",
        title="Teste",
        start_at=datetime(2026, 3, 10, 9, 0, tzinfo=TZ),
        end_at=datetime(2026, 3, 10, 10, 0, tzinfo=TZ),
    )
    deduped = unique_events([event, event])
    assert len(deduped) == 1
