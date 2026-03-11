from __future__ import annotations

from datetime import datetime
from zoneinfo import ZoneInfo

from calendar_workflow.briefing import generate_briefing
from calendar_workflow.config import load_config
from calendar_workflow.google_writer import GoogleEventPayload, create_google_event, should_invite_leticia
from calendar_workflow.ingest import load_all_sources
from calendar_workflow.normalize import unique_events
from calendar_workflow.router import route_event_request


def agenda_today() -> str:
    return generate_briefing()


def next_7_days() -> str:
    config = load_config()
    zone = ZoneInfo(config.timezone)
    now = datetime.now(tz=zone)
    events = unique_events(load_all_sources(config))
    upcoming = [event for event in events if now <= event.start_at <= now.replace(hour=23, minute=59, second=59)]
    lines = ['🗓 Hoje até o fim do dia']
    if not upcoming:
        lines.append('- nada restante hoje')
    else:
        for event in upcoming[:10]:
            label = 'dia todo' if event.all_day else event.start_at.strftime('%H:%M')
            lines.append(f'- {label} {event.title} [{event.source.value}]')
    return '\n'.join(lines)


def route_text(text: str) -> str:
    routed = route_event_request(text)
    lines = [
        f"Destino sugerido: {routed.destination}",
        f"Categoria: {routed.category.value}",
        f"Confirmação: {'sim' if routed.needs_confirmation else 'não'}",
        f"Motivo: {routed.reason}",
    ]
    if routed.reminders:
        lines.append(f"Lembretes: {', '.join(routed.reminders)}")
    return '\n'.join(lines)


def create_google_test_event(title: str, start_at: datetime, end_at: datetime) -> dict[str, object]:
    config = load_config()
    payload = GoogleEventPayload(
        title=title,
        start_at=start_at,
        end_at=end_at,
        calendar_id=config.google_calendar_id,
        timezone=config.timezone,
    )
    return create_google_event(payload)


def create_routed_google_event(title: str, start_at: datetime, end_at: datetime) -> dict[str, object]:
    config = load_config()
    routed = route_event_request(title)
    attendees = should_invite_leticia(routed.category.value, config.leticia_email)
    payload = GoogleEventPayload(
        title=title,
        start_at=start_at,
        end_at=end_at,
        calendar_id=config.google_calendar_id,
        timezone=config.timezone,
        attendees=attendees,
    )
    return create_google_event(payload)
