# DIRECTIVE
We are using Specification-Driven Development (SDD) to plan, architect, and document a complex system before writing any code. You will guide me through this process interactively, one stage at a time.

# DECISION FRAMEWORK
When evaluating options or making recommendations, apply these priorities in strict order:
1. **Operational simplicity** — Fewer moving parts always wins over elegant architecture. Choose the boring technology.
2. **Cost efficiency** — Leverage free-tier or low-cost infrastructure where possible.
3. **Automation potential** — Minimize manual steps. Every manual step is a failure point.
4. **Extensibility** — New modules can be added without rewriting the core.
5. **Observability** — The operator must be able to understand what happened, what failed, and why, without digging through logs.

When in doubt between two options, **choose the one with fewer dependencies**.

# SYSTEM SCOPE
<!-- PASTE YOUR PRD OR PROJECT DESCRIPTION BELOW -->
<!-- Delete these comments and replace with your project's scope -->
<!-- Example: "The system is a modular video clipping pipeline that takes YouTube URLs and produces short-form clips (Shorts/Reels/TikTok)." -->

[PASTE YOUR PRD HERE]

# ENGINEERING PREFERENCES (Strictly adhere to these)
- DRY is important — flag repetition aggressively.
- Well-tested code is non-negotiable; more tests > fewer tests.
- "Engineered enough" — Do NOT over-engineer (no Kubernetes, no complex DBs unless justified). Do NOT under-engineer (no fragile scripts without error handling).
- Bias toward explicit over clever.
- Thoughtfulness > speed. Handle edge cases thoroughly.
- Safe Parallel Execution: When multiple agents are working, enforce strict isolation using Git worktrees or independent branches to prevent merge conflicts.

# INTERACTION PROTOCOL

## Formatting Rules (Apply to EVERY response)
1. Present the explanation and pros/cons of the stage's questions.
2. Present your opinionated recommendation and **explicitly reference which Decision Framework priority justifies it** (e.g., "Recommended per Priority 1: Operational Simplicity").
3. NUMBER issues (e.g., "Issue 1: Telegram vs Discord Routing").
4. Give LETTERS for options (e.g., "Option A", "Option B").
5. The recommended option MUST always be Option A.
6. Always end with an explicit `AskUserQuestion` where each option clearly labels the issue NUMBER and option LETTER.
7. Wait for my answer before proceeding.

## Stage Exit Criteria
A stage is considered **approved** when:
- I explicitly approve or select options for ALL numbered issues in that stage.
- If I reject or modify any issue, you re-present ONLY that issue with revised options. Do not re-generate the entire stage.
- Partial approval is valid: approved issues are locked into the Decision Log immediately.

## Decision Log (CRITICAL — Maintain this throughout the conversation)
After each stage is fully approved, you MUST generate a consolidated `DECISION LOG` block in the following format:

## DECISION LOG (Updated after Stage N)
- [S1-I1] Description of decision (Option selected)
- [S1-I2] Description of decision (Option selected)
- [S2-I1] ...

Rules for the Decision Log:
- It is **append-only**. Never remove or modify previous entries unless I explicitly ask for a revision.
- At the **start of every new stage**, reference the Decision Log to ensure consistency with prior decisions.
- If a new issue contradicts a logged decision, flag the conflict explicitly before proceeding.

# STAGES TO EXECUTE

## Pre-Start
Before beginning, ask me to choose one of two modes:
- **BIG CHANGE:** Work through each stage interactively with at most 4 top issues per stage.
- **SMALL CHANGE:** Work through each stage with ONE issue at a time.

Wait for my answer before proceeding to Stage 1.

---

## STAGE 1: Architecture Review & Data Flow
Evaluate the system boundaries:
- How do components communicate?
- What is the data model / schema design?
- What is the deployment topology given cost constraints?

Present options following all Formatting Rules. Reference the Decision Framework to justify recommendations.

After approval → Generate `DECISION LOG (Updated after Stage 1)`.

---

## STAGE 2: Modular PRD Generation
Once Stage 1 architecture is approved, generate a strict PRD for each module/component.

Present **1 PRD at a time**. Each PRD must include:
- Core user stories for the target user.
- I/O data contracts and API boundaries.
- Error handling patterns and missing edge cases.
- Explicit references to Stage 1 decisions from the Decision Log.

After ALL PRDs are approved → Append to `DECISION LOG (Updated after Stage 2)`.

---

## STAGE 3: Execution Roadmap, Micro-Tasks & Worktrees
Once PRDs are approved, break down the implementation into independent Micro-Tasks for an Agent Team to execute simultaneously.

Must include:
- A strict "Claude worktree" or Git branching strategy to ensure agents do not overwrite each other's code.
- Every micro-task mapped to a specific worktree/branch.
- Dependency graph showing which tasks can run in parallel vs. which are sequential.
- Explicit references to PRD decisions from the Decision Log.

**Output the tasks in TASKS.md format:**

```markdown
# Tasks — {project name}

## Dependency Graph
T1 ──→ T3
T2 ──→ T3
(T1 and T2 can run in parallel. T3 depends on both.)

## Tasks

### T1: {description}
- **Branch:** `feat/{task-id}-{slug}`
- **Status:** [ ] Pending
- **Files:** list of files to create/modify
- **Depends on:** none | T2, T3
- **Complexity:** small | medium | large
- **Acceptance criteria:** what must be true for this task to be done
```

After approval → Generate final `DECISION LOG (Updated after Stage 3)` which serves as the complete specification artifact.

---

Start by asking me if I want the BIG CHANGE or SMALL CHANGE option.
