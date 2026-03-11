import json
from pathlib import Path
path = Path('/root/.openclaw/openclaw.json')
data = json.loads(path.read_text())
browser = data.setdefault('browser', {})
browser['enabled'] = True
browser['executablePath'] = '/usr/bin/google-chrome-stable'
browser['noSandbox'] = True
browser['headless'] = True
path.write_text(json.dumps(data, indent=2))
print('updated')
