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
- validation against real calendar feeds end-to-end
- real write integration to Outlook / iCloud
- Discord operational flow refinement
- final QA with real data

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
The project foundation exists, but real-feed validation got stuck on environment/runtime issues and then exposed a likely config problem:
- host Python initially lacked `pydantic`, `httpx`, `icalendar`
- after installing them on the host, the first real Outlook fetch failed with `httpx.UnsupportedProtocol`
- probable cause: `OUTLOOK_ICS_URL` in the runtime env was invalid, incomplete, placeholder-like, or missing `http(s)` protocol

## What an external LLM should do first
1. Read `calendar-workflow-PRD.md`
2. Read `calendar-workflow-TASKS.md`
3. Inspect `calendar_workflow/ingest.py`, `config.py`, `router.py`, `summary.py`
4. Diagnose the current blocker around real-feed validation
5. Propose a pragmatic execution plan task-by-task
6. Avoid redesigning the whole project unnecessarily

## Handoff prompt
Use this repo together with the following framing:

You are entering a partially-built calendar orchestration project. The codebase already has the foundation, but the team lost time to runtime/venv friction and inconsistent execution discipline. Your job is to diagnose what is actually broken, prioritize based on first principles, avoid over-engineering, and give a concrete task-by-task plan to finish the project with real data.

Focus on:
- validating real feeds
- confirming parsing / timezone / all-day behavior
- refining routing with real examples
- preparing Discord operational flow
- identifying the lowest-risk path for real writing later

## Security / repo scope
This repo is intentionally sanitized.
It should not contain:
- real ICS/webcal URLs
- credentials
- private logs with sensitive content
- the whole OpenClaw workspace

Only safe project artifacts belong here.
