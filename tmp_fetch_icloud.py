from calendar_workflow.config import load_config
from calendar_workflow.ingest import fetch_calendar, parse_ics
from calendar_workflow.models import CalendarSource

config = load_config()
content = fetch_calendar(config.icloud_family_url)
events = parse_ics(content, source=CalendarSource.ICLOUD_FAMILY, timezone_name=config.timezone)
print('icloud_bytes', len(content))
print('icloud_events', len(events))
if events:
    first = events[0]
    print('first', first.title, first.start_at.isoformat(), first.end_at.isoformat(), first.all_day)
