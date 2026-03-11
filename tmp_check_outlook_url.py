from pathlib import Path
path = Path('/root/.openclaw/credentials/calendar_sources.env')
for line in path.read_text().splitlines():
    if line.startswith('OUTLOOK_ICS_URL='):
        value = line.split('=', 1)[1].strip()
        print('has_value', bool(value))
        print('starts_http', value.startswith('http://') or value.startswith('https://'))
        print('starts_webcal', value.startswith('webcal://'))
        print('length', len(value))
        break
