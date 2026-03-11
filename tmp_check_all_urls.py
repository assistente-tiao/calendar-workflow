from pathlib import Path
keys = ['OUTLOOK_ICS_URL', 'CORA_ICS_URL', 'ICLOUD_FAMILY_URL']
values = {}
for line in Path('/root/.openclaw/credentials/calendar_sources.env').read_text().splitlines():
    if '=' not in line:
        continue
    key, value = line.split('=', 1)
    values[key.strip()] = value.strip()
for key in keys:
    value = values.get(key, '')
    print(key, 'present', bool(value), 'http', value.startswith('http://') or value.startswith('https://'), 'webcal', value.startswith('webcal://'), 'len', len(value))
