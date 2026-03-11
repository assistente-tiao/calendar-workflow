from pathlib import Path
path = Path('/root/.openclaw/credentials/calendar_sources.env')
for line in path.read_text().splitlines():
    if line.startswith('OUTLOOK_ICS_URL='):
        print(line.split('=', 1)[1].strip())
        break
