from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from zoneinfo import ZoneInfo

from calendar_workflow.briefing import generate_briefing
from calendar_workflow.config import load_config
from calendar_workflow.google_writer import (
    GoogleCreateResult,
    GoogleEventPayload,
    build_attendees,
    create_google_event,
)
from calendar_workflow.ingest import load_all_sources
from calendar_workflow.models import AssistedCreatePlan
from calendar_workflow.normalize import unique_events
from calendar_workflow.router import route_event_request


@dataclass(frozen=True)
class AssistedCreateResult:
    plan: AssistedCreatePlan
    created: GoogleCreateResult | None = None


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


def plan_assisted_google_event(title: str) -> AssistedCreatePlan:
    config = load_config()
    routed = route_event_request(title)
    attendees = build_attendees(routed.category.value, config.roger_email, config.leticia_email)
    return AssistedCreatePlan(
        title=title,
        category=routed.category,
        needs_confirmation=routed.needs_confirmation,
        reason=routed.reason,
        attendees=attendees,
        allowed_without_confirmation=not routed.needs_confirmation,
    )


def route_text(text: str) -> str:
    plan = plan_assisted_google_event(text)
    lines = [
        'Destino sugerido: google',
        f'Categoria: {plan.category.value}',
        f"Confirmação: {'sim' if plan.needs_confirmation else 'não'}",
        f'Motivo: {plan.reason}',
    ]
    if plan.attendees:
        lines.append(f"Attendees: {', '.join(plan.attendees)}")
    return '\n'.join(lines)


def create_google_test_event(title: str, start_at: datetime, end_at: datetime) -> GoogleCreateResult:
    config = load_config()
    payload = GoogleEventPayload(
        title=title,
        start_at=start_at,
        end_at=end_at,
        calendar_id=config.google_calendar_id,
        timezone=config.timezone,
        attendees=build_attendees('other', config.roger_email, config.leticia_email),
    )
    return create_google_event(payload)


def create_routed_google_event(
    title: str,
    start_at: datetime,
    end_at: datetime,
    *,
    confirmed: bool = False,
) -> AssistedCreateResult:
    config = load_config()
    plan = plan_assisted_google_event(title)
    if plan.needs_confirmation and not confirmed:
        return AssistedCreateResult(plan=plan)
    payload = GoogleEventPayload(
        title=title,
        start_at=start_at,
        end_at=end_at,
        calendar_id=config.google_calendar_id,
        timezone=config.timezone,
        attendees=plan.attendees,
    )
    return AssistedCreateResult(plan=plan, created=create_google_event(payload))
