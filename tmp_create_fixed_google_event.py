from datetime import datetime
from zoneinfo import ZoneInfo

from calendar_workflow.config import load_config
from calendar_workflow.google_writer import GoogleEventPayload, create_google_event

config = load_config()
zone = ZoneInfo(config.timezone)
start_at = datetime(2026, 3, 11, 11, 0, tzinfo=zone)
end_at = datetime(2026, 3, 11, 11, 30, tzinfo=zone)
payload = GoogleEventPayload(
    title='Teste 11h Roger attendee',
    start_at=start_at,
    end_at=end_at,
    calendar_id=config.google_calendar_id,
    timezone=config.timezone,
    attendees=('roger.oliveira.silva@outlook.com',),
)
print(create_google_event(payload))
