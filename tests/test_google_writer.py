from datetime import datetime
from zoneinfo import ZoneInfo

from calendar_workflow.google_writer import GoogleCreateResult, GoogleEventPayload, build_attendees

TZ = ZoneInfo('America/Sao_Paulo')


def test_google_event_payload_builds_attendees() -> None:
    payload = GoogleEventPayload(
        title='Teste',
        start_at=datetime(2026, 3, 11, 10, 0, tzinfo=TZ),
        end_at=datetime(2026, 3, 11, 11, 0, tzinfo=TZ),
        calendar_id='abc',
        attendees=('leticia@example.com',),
    )
    body = payload.to_google_json()
    assert body['summary'] == 'Teste'
    assert body['attendees'][0]['email'] == 'leticia@example.com'
    assert body['start']['timeZone'] == 'America/Sao_Paulo'


def test_build_attendees_always_includes_roger() -> None:
    attendees = build_attendees('other', 'roger@example.com', 'leticia@example.com')
    assert attendees == ('roger@example.com',)


def test_build_attendees_includes_leticia_for_family() -> None:
    attendees = build_attendees('familia', 'roger@example.com', 'leticia@example.com')
    assert attendees == ('roger@example.com', 'leticia@example.com')


def test_google_create_result_supports_structured_success() -> None:
    result = GoogleCreateResult(
        ok=True,
        event_id='abc',
        html_link='https://example.com',
        summary='Teste',
        start='2026-03-11T10:00:00-03:00',
        end='2026-03-11T11:00:00-03:00',
        attendees=('roger@example.com',),
    )
    assert result.ok is True
    assert result.event_id == 'abc'
