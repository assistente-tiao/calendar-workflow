from __future__ import annotations

from pathlib import Path
from typing import Final

from pydantic import BaseModel, ConfigDict, Field

CREDENTIAL_FILES: Final[tuple[Path, ...]] = (
    Path("/root/.openclaw/credentials/calendar_sources.env"),
    Path("/root/.openclaw/credentials/calendar_workflow.env"),
)


class CalendarConfig(BaseModel):
    model_config = ConfigDict(frozen=True)

    outlook_ics_url: str = Field(alias="OUTLOOK_ICS_URL")
    cora_ics_url: str = Field(alias="CORA_ICS_URL")
    icloud_family_url: str = Field(alias="ICLOUD_FAMILY_URL")
    google_calendar_id: str = Field(default="", alias="GOOGLE_CALENDAR_ID")
    leticia_email: str = Field(default="", alias="LETICIA_EMAIL")
    roger_email: str = Field(default="", alias="ROGER_EMAIL")
    timezone: str = Field(default="America/Sao_Paulo", alias="TIMEZONE")
    discord_briefing_hour: int = Field(default=7, alias="DISCORD_BRIEFING_HOUR")


def _parse_env_file(path: Path) -> dict[str, str]:
    values: dict[str, str] = {}
    if not path.exists():
        return values
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        values[key.strip()] = value.strip()
    return values


def load_config() -> CalendarConfig:
    merged: dict[str, str] = {}
    for path in CREDENTIAL_FILES:
        merged.update(_parse_env_file(path))
    return CalendarConfig.model_validate(merged)
