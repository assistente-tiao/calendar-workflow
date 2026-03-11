from datetime import datetime
from zoneinfo import ZoneInfo

from calendar_workflow.models import CalendarEvent, CalendarSource
from calendar_workflow.presentation import busy_count, visible_for_briefing

TZ = ZoneInfo('America/Sao_Paulo')


def test_busy_placeholder_hidden_from_briefing() -> None:
    events = [
        CalendarEvent(
            source=CalendarSource.CORA,
            external_id='1',
            title='Busy',
            start_at=datetime(2026, 3, 10, 9, 0, tzinfo=TZ),
            end_at=datetime(2026, 3, 10, 10, 0, tzinfo=TZ),
        ),
        CalendarEvent(
            source=CalendarSource.OUTLOOK,
            external_id='2',
            title='Teste',
            start_at=datetime(2026, 3, 10, 11, 0, tzinfo=TZ),
            end_at=datetime(2026, 3, 10, 12, 0, tzinfo=TZ),
        ),
    ]
    visible = visible_for_briefing(events)
    assert len(visible) == 1
    assert visible[0].title == 'Teste'
    assert busy_count(events) == 1
