#!/usr/bin/env bash
set -euo pipefail
python3 -m pip install --break-system-packages --ignore-installed pydantic httpx icalendar python-dotenv pytest
