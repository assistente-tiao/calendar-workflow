from __future__ import annotations

import json
import subprocess
from dataclasses import dataclass, field
from datetime import datetime
from typing import Any


class GoogleWriterError(RuntimeError):
    pass


@dataclass(frozen=True)
class GoogleEventPayload:
    title: str
    start_at: datetime
    end_at: datetime
    calendar_id: str
    description: str | None = None
    all_day: bool = False
    attendees: tuple[str, ...] = field(default_factory=tuple)
    timezone: str = 'America/Sao_Paulo'

    def to_google_json(self) -> dict[str, Any]:
        body: dict[str, Any] = {'summary': self.title}
        if self.description:
            body['description'] = self.description
        if self.all_day:
            body['start'] = {'date': self.start_at.date().isoformat()}
            body['end'] = {'date': self.end_at.date().isoformat()}
        else:
            body['start'] = {'dateTime': self.start_at.isoformat(), 'timeZone': self.timezone}
            body['end'] = {'dateTime': self.end_at.isoformat(), 'timeZone': self.timezone}
        if self.attendees:
            body['attendees'] = [{'email': email} for email in self.attendees]
        return body


@dataclass(frozen=True)
class GoogleCreateResult:
    ok: bool
    event_id: str | None
    html_link: str | None
    summary: str
    start: str
    end: str
    attendees: tuple[str, ...]
    duplicate: bool = False
    error: str | None = None
    raw: dict[str, Any] = field(default_factory=dict)


def _run_gws(command: list[str]) -> dict[str, Any]:
    result = subprocess.run(command, check=True, capture_output=True, text=True)
    lines = [line for line in result.stdout.splitlines() if line.strip() and not line.startswith('Using keyring backend:')]
    if not lines:
        raise GoogleWriterError('gws retornou vazio')
    return json.loads('\n'.join(lines))


def list_google_events(calendar_id: str, *, time_min: str | None = None, time_max: str | None = None) -> list[dict[str, Any]]:
    params: dict[str, Any] = {'calendarId': calendar_id, 'singleEvents': True, 'orderBy': 'startTime'}
    if time_min:
        params['timeMin'] = time_min
    if time_max:
        params['timeMax'] = time_max
    response = _run_gws(['gws', 'calendar', 'events', 'list', '--params', json.dumps(params)])
    return list(response.get('items', []))


def build_attendees(category: str, roger_email: str, leticia_email: str) -> tuple[str, ...]:
    attendees: list[str] = []
    if roger_email:
        attendees.append(roger_email)
    family_categories = {'familia', 'viagem'}
    if leticia_email and category in family_categories:
        attendees.append(leticia_email)
    return tuple(attendees)


def _find_duplicate(payload: GoogleEventPayload) -> dict[str, Any] | None:
    events = list_google_events(
        payload.calendar_id,
        time_min=payload.start_at.isoformat(),
        time_max=payload.end_at.isoformat(),
    )
    wanted_attendees = sorted(payload.attendees)
    for event in events:
        if event.get('summary') != payload.title:
            continue
        start = event.get('start', {}).get('dateTime') or event.get('start', {}).get('date')
        end = event.get('end', {}).get('dateTime') or event.get('end', {}).get('date')
        attendee_emails = sorted(item.get('email', '') for item in event.get('attendees', []))
        if start == payload.to_google_json()['start'].get('dateTime', payload.to_google_json()['start'].get('date')) and end == payload.to_google_json()['end'].get('dateTime', payload.to_google_json()['end'].get('date')) and attendee_emails == wanted_attendees:
            return event
    return None


def _normalize_result(raw: dict[str, Any], *, duplicate: bool = False, error: str | None = None) -> GoogleCreateResult:
    attendees = tuple(item.get('email', '') for item in raw.get('attendees', []))
    start = raw.get('start', {}).get('dateTime') or raw.get('start', {}).get('date', '')
    end = raw.get('end', {}).get('dateTime') or raw.get('end', {}).get('date', '')
    return GoogleCreateResult(
        ok=error is None,
        event_id=raw.get('id'),
        html_link=raw.get('htmlLink'),
        summary=raw.get('summary', ''),
        start=start,
        end=end,
        attendees=attendees,
        duplicate=duplicate,
        error=error,
        raw=raw,
    )


def create_google_event(payload: GoogleEventPayload) -> GoogleCreateResult:
    if not payload.calendar_id:
        raise GoogleWriterError('GOOGLE_CALENDAR_ID ausente')
    duplicate = _find_duplicate(payload)
    if duplicate is not None:
        return _normalize_result(duplicate, duplicate=True)
    allowed_extra_guests = set(payload.attendees)
    if not all('@' in guest for guest in allowed_extra_guests):
        raise GoogleWriterError('attendee inválido')
    raw = _run_gws([
        'gws',
        'calendar',
        'events',
        'insert',
        '--params',
        json.dumps({'calendarId': payload.calendar_id}),
        '--json',
        json.dumps(payload.to_google_json(), ensure_ascii=False),
    ])
    return _normalize_result(raw)
