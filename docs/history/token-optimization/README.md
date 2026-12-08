# Improvement documentation

> **Archived 2026-12-08.** On 2026-12-08 the Agent Skills set moved to the repository root and `simple-agents/` was removed; it stays in git history.
> Paths named below, such as `simple-agents/...` and `copilot-skills-lab/...`, no longer exist. The body is kept unchanged as a record of the earlier initiative.

This folder tracks improvements to the GitHub Copilot customization files in `.github/` (pre-move path; since 09c275c they live in `simple-agents/.github/`). It is for maintainers of the agent/prompts/instructions, not for end users (end users should read `guide/`).

## Current initiative — 2026-10-07

Two parallel improvements:

1. **Token optimization** — reduce the context cost of agent invocations and prompt runs without weakening any rule, format, or workflow. Baseline: `/document-program` consumed ~7% of the context window.
2. **Zowe bracket-folder rule** — give the agent a rule for workspace folders added temporarily via Zowe Explorer "Add to Workspace", which appear as `[QUALIFIER]DATASET.NAME` (e.g., `[SDEV]HLQ.SRC.COBOL`).

## Files in this folder

| File | Purpose |
|---|---|
| `TASKS.md` | The task list for the current initiative. Checked off as each task completes |
| `PROGRESS.md` | Status log with timestamps for each change |
| `CHANGES.md` | Detailed before/after documentation of every rule change, with reasoning |
| `BASELINE.md` | Pre-change metrics (file sizes, token estimates) for comparison |
| `README.md` | This file |

## How to use

- When starting new improvements, update `TASKS.md` with the new task list.
- Record progress in `PROGRESS.md` as items complete, with the date.
- Document each change in `CHANGES.md` with the reasoning so future maintainers understand the intent.
- Keep `BASELINE.md` as the historical record; do not rewrite it.
