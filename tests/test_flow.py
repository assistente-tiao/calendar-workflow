from datetime import datetime
from zoneinfo import ZoneInfo

from calendar_workflow.flow import plan_assisted_google_event, route_text

TZ = ZoneInfo('America/Sao_Paulo')


def test_route_text_mentions_google_and_roger() -> None:
    output = route_text('Leticia em Curitiba')
    assert 'google' in output.casefold()
    assert 'roger.oliveira.silva@outlook.com' in output


def test_plan_work_event_requires_confirmation() -> None:
    plan = plan_assisted_google_event('Roger na Kaszek')
    assert plan.needs_confirmation is True


def test_plan_family_event_includes_leticia() -> None:
    plan = plan_assisted_google_event('Leticia em Curitiba')
    assert 'leticia@jea.com.br' in plan.attendees
