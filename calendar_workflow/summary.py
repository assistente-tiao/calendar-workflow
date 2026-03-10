from __future__ import annotations

from datetime import datetime

from calendar_workflow.conflicts import detect_conflicts
from calendar_workflow.models import CalendarEvent
from calendar_workflow.normalize import events_for_day, events_for_next_days
from calendar_workflow.presentation import busy_count, visible_for_briefing


def render_briefing(events: list[CalendarEvent], now: datetime) -> str:
    today = events_for_day(events, now.date())
    visible_today = visible_for_briefing(today)
    upcoming = events_for_next_days(events, now=now, days=7)
    visible_upcoming = visible_for_briefing(upcoming)
    conflicts = detect_conflicts(today)
    today_busy_blocks = busy_count(today)

    lines: list[str] = []
    lines.append("📅 Hoje")
    if not visible_today:
        lines.append("- sem compromissos detalhados")
    else:
        for event in visible_today:
            time_label = "dia todo" if event.all_day else event.start_at.strftime("%H:%M")
            lines.append(f"- {time_label} {event.title} [{event.source.value}]")
    if today_busy_blocks:
        lines.append(f"- + {today_busy_blocks} blocos ocupados da Cora")

    lines.append("")
    lines.append("⚠️ Atenção")
    visible_conflicts = [
        conflict for conflict in conflicts
        if all(event.title.strip().casefold() != 'busy' for event in conflict.events)
    ]
    if not visible_conflicts:
        if today_busy_blocks:
            lines.append("- há blocos ocupados na Cora; usar isso como indisponibilidade")
        else:
            lines.append("- sem conflitos claros hoje")
    else:
        for conflict in visible_conflicts:
            lines.append(f"- {conflict.summary}")

    lines.append("")
    lines.append("🗓 Próximos 7 dias")
    future_only = [event for event in visible_upcoming if event.start_at.date() != now.date()]
    if not future_only:
        lines.append("- nada crítico nos próximos 7 dias")
    else:
        for event in future_only[:5]:
            lines.append(f"- {event.start_at.strftime('%a %d/%m %H:%M')} {event.title}")

    lines.append("")
    lines.append("🎯 Alerta do dia")
    if visible_conflicts:
        lines.append("- teu dia tem atrito. Melhor evitar encaixe novo.")
    elif today_busy_blocks >= 3:
        lines.append("- a Cora indica agenda ocupada. Checa disponibilidade antes de encaixar algo.")
    elif len(visible_today) >= 4:
        lines.append("- agenda cheia. Protege a próxima janela livre.")
    else:
        lines.append("- dia controlado. Dá pra encaixar algo curto se precisar.")

    return "\n".join(lines)
