from __future__ import annotations

from calendar_workflow.models import EventCategory, RoutedEvent

FAMILY_KEYWORDS = (
    "leticia",
    "família",
    "familia",
    "sogro",
    "sogra",
    "jacarei",
    "praia",
    "anivers",
    "roger na ",
    "leticia em ",
    "viagem internacional",
)
WORK_KEYWORDS = (
    "cora",
    "kaszek",
    "escritorio",
    "escritório",
    "reunião",
    "reuniao",
    "cliente",
)
TRAVEL_KEYWORDS = ("viagem", "voo", "aeroporto", "hotel")
FRIENDS_KEYWORDS = ("amigos", "bar", "churrasco")
PARTY_KEYWORDS = ("festa", "casamento", "aniversário", "aniversario")
HEALTH_KEYWORDS = ("médico", "medico", "dentista", "consulta", "exame")


def classify_text(text: str) -> EventCategory:
    lowered = text.casefold()
    if any(keyword in lowered for keyword in WORK_KEYWORDS):
        return EventCategory.WORK
    if any(keyword in lowered for keyword in FAMILY_KEYWORDS):
        return EventCategory.FAMILY
    if any(keyword in lowered for keyword in TRAVEL_KEYWORDS):
        return EventCategory.TRAVEL
    if any(keyword in lowered for keyword in FRIENDS_KEYWORDS):
        return EventCategory.FRIENDS
    if any(keyword in lowered for keyword in PARTY_KEYWORDS):
        return EventCategory.PARTIES
    if any(keyword in lowered for keyword in HEALTH_KEYWORDS):
        return EventCategory.PERSONAL
    return EventCategory.OTHER


def reminders_for_category(category: EventCategory) -> tuple[str, ...]:
    mapping = {
        EventCategory.WORK: (),
        EventCategory.PERSONAL: ("1 dia antes",),
        EventCategory.FAMILY: ("1 dia antes",),
        EventCategory.TRAVEL: ("1 semana antes", "24h antes"),
        EventCategory.FRIENDS: ("1 dia antes",),
        EventCategory.PARTIES: ("1 dia antes",),
        EventCategory.OTHER: ("2h antes",),
    }
    return mapping[category]


def route_event_request(title: str) -> RoutedEvent:
    category = classify_text(title)
    if category is EventCategory.WORK:
        return RoutedEvent(
            title=title,
            category=category,
            destination="confirmar",
            needs_confirmation=True,
            reason="Evento de trabalho sempre exige confirmação antes de gravar.",
            reminders=reminders_for_category(category),
        )
    if category is EventCategory.FAMILY:
        return RoutedEvent(
            title=title,
            category=category,
            destination="icloud",
            needs_confirmation=True,
            reason="Evento com contexto familiar/Letícia deve ir para o iCloud no começo.",
            reminders=reminders_for_category(category),
        )
    return RoutedEvent(
        title=title,
        category=category,
        destination="outlook",
        needs_confirmation=False,
        reason="Evento pessoal padrão vai para o Outlook pessoal.",
        reminders=reminders_for_category(category),
    )
