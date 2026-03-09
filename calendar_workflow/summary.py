from __future__ import annotations

from datetime import datetime

from calendar_workflow.conflicts import detect_conflicts
from calendar_workflow.models import CalendarEvent
from calendar_workflow.normalize import events_for_day, events_for_next_days


def render_briefing(events: list[CalendarEvent], now: datetime) -> str:
    today = events_for_day(events, now.date())
    upcoming = events_for_next_days(events, now=now, days=7)
    conflicts = detect_conflicts(today)

    lines: list[str] = []
    lines.append("📅 Hoje")
    if not today:
        lines.append("- sem compromissos")
    else:
        for event in today:
            time_label = "dia todo" if event.all_day else event.start_at.strftime("%H:%M")
            lines.append(f"- {time_label} {event.title} [{event.source.value}]")

    lines.append("")
    lines.append("⚠️ Atenção")
    if not conflicts:
        lines.append("- sem conflitos claros hoje")
    else:
        for conflict in conflicts:
            lines.append(f"- {conflict.summary}")

    lines.append("")
    lines.append("🗓 Próximos 7 dias")
    future_only = [event for event in upcoming if event.start_at.date() != now.date()]
    if not future_only:
        lines.append("- nada crítico nos próximos 7 dias")
    else:
        for event in future_only[:5]:
            lines.append(f"- {event.start_at.strftime('%a %d/%m %H:%M')} {event.title}")

    lines.append("")
    lines.append("🎯 Alerta do dia")
    if conflicts:
        lines.append("- teu dia tem atrito. Melhor evitar encaixe novo.")
    elif len(today) >= 4:
        lines.append("- agenda cheia. Protege a próxima janela livre.")
    else:
        lines.append("- dia controlado. Dá pra encaixar algo curto se precisar.")

    return "\n".join(lines)
