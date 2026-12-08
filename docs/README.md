# Improvement documentation

This folder tracks initiatives that improve the production Copilot customization in `simple-agents/.github/`. Each initiative lives in its own subfolder with its own README, task list, progress log, and change log.

This folder is for maintainers of the toolkit. End users should read [`guide/`](../guide/README.md).

## Initiatives

| Folder | Dates | Summary |
|---|---|---|
| [`token-optimization/`](token-optimization/README.md) | 2026-10-07 | Five optimization passes on the agent, prompts, and instruction files: condensed response modes, de-duplicated rules, added Zowe `[QUALIFIER]DATASET.NAME` folder handling, added dependency-analysis reuse, trimmed chat answers to stop duplicating file content, added French-language rule. Combined effect: loaded instruction files ~11-14% fewer lines (Inference for token impact; Not validated in the current environment.). Four rules dropped by these passes are restored on branch `fix/skills-lab` (see [CHANGES.md](token-optimization/CHANGES.md)). |
| [`skills-experiment/`](skills-experiment/README.md) | 2026-10-07 / 2026-10-08 | Isolated evaluation of a skills-based architecture. Two parallel folders at the repo root: [`simple-agents/`](../simple-agents/README.md) (production; originally a snapshot, now the live `.github/` home since 09c275c) and [`copilot-skills-lab/`](../copilot-skills-lab/README.md) (experimental, opt-in workspace folder). Produced side-by-side guides, mapping, honest comparison, and staged migration recommendations. |

**Migration note.** Since commit 09c275c the production files live in `simple-agents/.github/` instead of the repository root `.github/`. Users must now add `agents-prompts/simple-agents/` as the workspace folder instead of the repository root (or copy `simple-agents/.github/` for the fallback setup). The rules themselves are unchanged by the move. Add only one of `simple-agents/` or `copilot-skills-lab/` per VS Code window.

## Pattern for a new initiative

When you start a new initiative:

1. Create a new subfolder under `docs/` named after the initiative.
2. Inside, add at minimum:
   - `README.md` — overview and navigation.
   - `TASKS.md` — the task list, with T-N IDs continuing from the last initiative's final ID so numbering stays stable across initiatives.
   - `PROGRESS.md` — status log with timestamps per phase.
   - `CHANGES.md` — detailed before/after excerpts for every rule change, with reasoning.
3. Optional, when useful:
   - `BASELINE.md` — pre-change metrics (file sizes, token estimates). Append-only; do not rewrite.
   - `IMPLEMENTATION.md` — full file inventory with per-layer rationale (used in large initiatives like `skills-experiment/`).
   - `RISKS.md` — risks, limitations, and compatibility caveats.
   - A source-spec file (e.g., `task.md`) if the user placed one.
4. Register the initiative in this `README.md`'s Initiatives table.

Future initiatives extend this folder; the two existing ones (`token-optimization/`, `skills-experiment/`) are the pattern.
