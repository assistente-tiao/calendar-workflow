from __future__ import annotations

from datetime import datetime
from enum import StrEnum

from pydantic import BaseModel, ConfigDict, Field


class CalendarSource(StrEnum):
    OUTLOOK = "outlook"
    CORA = "cora"
    ICLOUD_FAMILY = "icloud_family"


class EventCategory(StrEnum):
    WORK = "trabalho"
    PERSONAL = "pessoal"
    FAMILY = "familia"
    TRAVEL = "viagem"
    FRIENDS = "amigos"
    PARTIES = "festas"
    OTHER = "outros"


class CalendarEvent(BaseModel):
    model_config = ConfigDict(frozen=True)

    source: CalendarSource
    external_id: str
    title: str
    start_at: datetime
    end_at: datetime
    all_day: bool = False
    location: str | None = None
    description: str | None = None
    raw_category: str | None = None


class CalendarWindow(BaseModel):
    model_config = ConfigDict(frozen=True)

    start_at: datetime
    end_at: datetime


class Conflict(BaseModel):
    model_config = ConfigDict(frozen=True)

    kind: str
    summary: str
    events: tuple[CalendarEvent, ...]


class RoutedEvent(BaseModel):
    model_config = ConfigDict(frozen=True)

    title: str
    category: EventCategory
    destination: str
    needs_confirmation: bool
    reason: str
    reminders: tuple[str, ...] = Field(default_factory=tuple)


class AssistedCreatePlan(BaseModel):
    model_config = ConfigDict(frozen=True)

    title: str
    category: EventCategory
    needs_confirmation: bool
    reason: str
    attendees: tuple[str, ...] = Field(default_factory=tuple)
    allowed_without_confirmation: bool = False
