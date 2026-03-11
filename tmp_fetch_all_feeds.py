from calendar_workflow.config import load_config
from calendar_workflow.ingest import fetch_calendar, parse_ics
from calendar_workflow.models import CalendarSource

config = load_config()
for source, url in [
    (CalendarSource.OUTLOOK, config.outlook_ics_url),
    (CalendarSource.CORA, config.cora_ics_url),
    (CalendarSource.ICLOUD_FAMILY, config.icloud_family_url),
]:
    content = fetch_calendar(url)
    events = parse_ics(content, source=source, timezone_name=config.timezone)
    print(source.value, 'bytes', len(content), 'events', len(events))
    if events:
        first = events[0]
        print('first', first.title, first.start_at.isoformat(), first.end_at.isoformat(), first.all_day)
