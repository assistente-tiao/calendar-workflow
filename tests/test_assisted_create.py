from datetime import datetime
from zoneinfo import ZoneInfo

from calendar_workflow.flow import create_routed_google_event, route_text

TZ = ZoneInfo('America/Sao_Paulo')


def test_work_event_returns_plan_without_create() -> None:
    result = create_routed_google_event(
        'Reunião com cliente Cora',
        datetime(2026, 3, 12, 10, 0, tzinfo=TZ),
        datetime(2026, 3, 12, 11, 0, tzinfo=TZ),
        confirmed=False,
    )
    assert result.plan.needs_confirmation is True
    assert result.created is None


def test_route_text_explains_confirmation_for_work() -> None:
    output = route_text('Reunião com cliente Cora')
    assert 'Confirmação: sim' in output
