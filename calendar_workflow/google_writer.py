from __future__ import annotations

import json
import subprocess
from dataclasses import dataclass, field
from datetime import datetime
from typing import Any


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
        body: dict[str, Any] = {
            'summary': self.title,
        }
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


def create_google_event(payload: GoogleEventPayload) -> dict[str, Any]:
    command = [
        'gws',
        'calendar',
        'events',
        'insert',
        '--params',
        json.dumps({'calendarId': payload.calendar_id}),
        '--json',
        json.dumps(payload.to_google_json(), ensure_ascii=False),
    ]
    result = subprocess.run(command, check=True, capture_output=True, text=True)
    lines = [line for line in result.stdout.splitlines() if line.strip() and not line.startswith('Using keyring backend:')]
    return json.loads('\n'.join(lines))


def should_invite_leticia(category: str, leticia_email: str) -> tuple[str, ...]:
    family_categories = {'familia', 'viagem'}
    if leticia_email and category in family_categories:
        return (leticia_email,)
    return ()
