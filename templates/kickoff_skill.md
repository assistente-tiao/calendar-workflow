---
name: kickoff
description: Initialize a new project from a PRD. Generates CLAUDE.md, TASKS.md, and LEARNINGS.md. Use when starting a fresh project or resetting project configuration.
---

# /kickoff — Project Initialization

You are initializing a project for development with AI coding agents.

## Step 1: Read the PRD

Look for a PRD file in the project. Check these locations in order:
- `prompts/PRD.md`
- `PRD.md`
- `docs/PRD.md`

If no PRD is found, ask the user to describe the project or provide a PRD path.

Read the PRD thoroughly. Extract:
- Project name and purpose
- Tech stack (language, framework, runtime, dependencies)
- Database / storage approach
- Deployment target and infrastructure
- User-facing interfaces (web, CLI, bot, API)
- External APIs and their constraints (auth, rate limits)
- Domain context (glossary, business rules)
- Known gaps and pending work

## Step 2: Generate CLAUDE.md

Read the base template at `${CLAUDE_SKILL_DIR}/templates/CLAUDE-BASE.md`.

Fill ALL `[PROJECT-SPECIFIC]` sections using information extracted from the PRD:
- `[PROJECT-SPECIFIC: STACK]` — language, framework, runtime
- `[PROJECT-SPECIFIC: DATABASE]` — storage choice, access method
- `[PROJECT-SPECIFIC: INFRASTRUCTURE]` — hosting, deploy method, resource limits
- `[PROJECT-SPECIFIC: INTERFACES]` — primary/secondary interfaces, protocols
- `[PROJECT-SPECIFIC: EXTERNAL APIS]` — each API with name, purpose, auth, rate limits
- `[PROJECT-SPECIFIC: DOMAIN CONTEXT]` — domain, glossary, business rules

If the project involves content generation / video processing, also append the content from `${CLAUDE_SKILL_DIR}/templates/extension-content-generation.md` if it exists.

Write the filled CLAUDE.md to the project root.

## Step 3: Generate TASKS.md

Read the template at `${CLAUDE_SKILL_DIR}/templates/TASKS-template.md`.

From the PRD, extract:
- Gaps and pending items (look for sections like "Gaps", "TODO", "Pending", "Next Steps")
- Features not yet implemented
- Quality improvements needed
- Infrastructure tasks

Generate a TASKS.md with:
- Each gap/pending item as a task (T1, T2, T3...)
- Priority based on PRD (ALTA → first, MEDIA → middle, BAIXA → last)
- Dependency graph showing which tasks can run in parallel
- Realistic complexity estimates (small/medium/large)
- Acceptance criteria from the PRD

Write TASKS.md to the project root.

## Step 4: Generate LEARNINGS.md

Read the template at `${CLAUDE_SKILL_DIR}/templates/LEARNINGS-template.md`.

Pre-fill with information already known from the PRD:
- Tools & Libraries already in use (from pyproject.toml or package.json)
- Architectural decisions already made (from PRD)
- Any gotchas mentioned in the PRD

Write LEARNINGS.md to the project root.

## Step 5: Initialize git (if needed)

If the project is not a git repository:
1. Run `git init`
2. Create a `.gitignore` appropriate for the stack
3. Stage all files: `git add -A`
4. Create initial commit: `git commit -m "chore: project scaffold with CLAUDE.md, TASKS.md, LEARNINGS.md"`

If git already exists, suggest the user commit the new files.

## Step 6: Report

Present a summary:
- CLAUDE.md: which sections were filled, any that need manual review
- TASKS.md: number of tasks, dependency graph overview
- LEARNINGS.md: what was pre-filled
- Suggested next step: "Run `/start` to see available tasks and begin working"
