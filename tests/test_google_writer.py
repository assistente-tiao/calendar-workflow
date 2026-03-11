from datetime import datetime
from zoneinfo import ZoneInfo

from calendar_workflow.google_writer import GoogleEventPayload, should_invite_leticia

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


def test_should_invite_leticia_for_family() -> None:
    attendees = should_invite_leticia('familia', 'leticia@example.com')
    assert attendees == ('leticia@example.com',)


def test_should_not_invite_leticia_for_personal() -> None:
    attendees = should_invite_leticia('pessoal', 'leticia@example.com')
    assert attendees == ()
