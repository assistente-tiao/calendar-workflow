from __future__ import annotations

from datetime import datetime
from zoneinfo import ZoneInfo

from calendar_workflow.briefing import generate_briefing
from calendar_workflow.config import load_config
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
