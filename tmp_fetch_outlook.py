from calendar_workflow.config import load_config
from calendar_workflow.ingest import fetch_calendar, parse_ics
from calendar_workflow.models import CalendarSource

config = load_config()
content = fetch_calendar(config.outlook_ics_url)
events = parse_ics(content, source=CalendarSource.OUTLOOK, timezone_name=config.timezone)
print('outlook_bytes', len(content))
print('outlook_events', len(events))
if events:
    first = events[0]
    print('first', first.title, first.start_at.isoformat(), first.end_at.isoformat(), first.all_day)
