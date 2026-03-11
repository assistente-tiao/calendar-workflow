from calendar_workflow.config import load_config
from calendar_workflow.ingest import fetch_calendar

config = load_config()
for name, url in [
    ('outlook', config.outlook_ics_url),
    ('cora', config.cora_ics_url),
    ('icloud', config.icloud_family_url),
]:
    content = fetch_calendar(url)
    print(name, 'bytes', len(content), 'prefix', repr(content[:60]))
