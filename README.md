# Calendar Workflow

## What this repository is
This repository contains the current implementation and handoff material for the **Calendar Workflow** project.

Goal: consolidate Roger's calendars (Outlook, Cora Google Calendar, iCloud family), detect conflicts, generate briefing output, and route new events to the correct destination with low error.

## Current project status
Implemented foundation:
- calendar ingestion via ICS / webcal
- event normalization
- conflict detection
- briefing generation
- initial routing logic (Outlook vs iCloud vs confirmation)
- CLI helpers
- automated tests for the core logic

Still pending:
- real write integration to Outlook / iCloud
- final QA of write flows with real data

Latest progress added after the initial handoff:
- Outlook, Cora and iCloud feeds were all validated with real data
- briefing output was refined so Cora `Busy` blocks are treated as occupancy instead of noisy meeting titles
- host-Python fallback path was stabilized via `setup_host.sh`
- CLI gained operational commands and project checkpoint support

## Important business rules
- Personal events go to **Outlook** by default.
- Work-related events always require confirmation first.
- Family / Leticia coordination events should go to **iCloud**.
- Cora calendar is currently treated as **read-only** in the MVP.

Examples of family/contextual events:
- `Leticia em Curitiba`
- `Roger na Kaszek`
- birthdays
- beach trips
- family travel
- events that indicate absence/displacement coordination with Leticia

## Relevant files
- `calendar_workflow/` → main code
- `tests/` → automated tests
- `calendar-workflow-PRD.md` → product / architecture context
- `calendar-workflow-TASKS.md` → task breakdown
- `.env.example` → expected environment variables
- `setup_host.sh` → pragmatic host setup script

## Environment variables expected
Copy values into a private env file outside git:
- `OUTLOOK_ICS_URL`
- `CORA_ICS_URL`
- `ICLOUD_FAMILY_URL`
- `TIMEZONE`
- `DISCORD_BRIEFING_HOUR`

Do **not** commit real URLs or credentials.

## VPS / runtime context
This project was developed inside an OpenClaw workspace on a VPS.

Relevant context:
- Ubuntu VPS
- OpenClaw runtime / gateway with intermittent exec approval friction
- Python virtualenv behavior became inconsistent during real-feed validation
- Host Python was later used as a pragmatic fallback path

## Main issue currently under investigation
The original blocker around feed validation has been reduced a lot.
Current validated state:
- Outlook feed works
- Cora feed works
- iCloud feed works
- consolidated briefing works
- routing works
- checkpoint mechanism works

Remaining hard problem:
- real write integration to Outlook / iCloud

## What an external LLM should do first
1. Read `calendar-workflow-PRD.md`
2. Read `calendar-workflow-TASKS.md`
3. Inspect `calendar_workflow/ingest.py`, `config.py`, `router.py`, `summary.py`, `flow.py`, `checkpoint.py`
4. Focus on the remaining gap: real write integration and final QA
5. Avoid redesigning the whole project unnecessarily

## Handoff prompt
Use this repo together with the following framing:

You are entering a partially-built calendar orchestration project. The codebase already has the foundation, and feed validation is now working with real data. Your job is to diagnose the best low-risk path to complete real writing to Outlook/iCloud, tighten QA, and finish the project without unnecessary redesign.

Focus on:
- preserving the working read path
- refining routing and operational flow
- selecting the lowest-risk write strategy
- finalizing QA and delivery

## Security / repo scope
This repo is intentionally sanitized.
It should not contain:
- real ICS/webcal URLs
- credentials
- private logs with sensitive content
- the whole OpenClaw workspace

Only safe project artifacts belong here.
