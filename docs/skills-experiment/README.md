# Skills-experiment initiative — overview

This folder tracks the **skills-based architecture experiment** performed on 2026-10-07/08. The initiative preserves the production Copilot customization in `.github/` unchanged and adds two parallel folders at the repository root:

- **`../../simple-agents/`** — a verbatim snapshot of the production implementation (17 files + 2 docs). Not loaded by Copilot; captured for comparison.
- **`../../copilot-skills-lab/`** — an experimental skills-based alternative (49 files). Not loaded by Copilot; intended as a design artifact for evaluation.

The production implementation continues to work exactly as before.

## What's in this folder

| File | Purpose |
|---|---|
| `README.md` (this file) | Overview and navigation |
| `TASKS.md` | Task list for the initiative, grouped by phase |
| `PROGRESS.md` | Status log with timestamps per phase |
| `IMPLEMENTATION.md` | What was built, with the file inventory and rationale |
| `RISKS.md` | Risks, limitations, and GitHub Copilot compatibility caveats |

## Where to read next

If you want to **understand each approach as a pattern**:

- `../../simple-agents/GUIDE.md` — the production (one-agent + prompts + instructions) pattern.
- `../../copilot-skills-lab/GUIDE.md` — the experimental (orchestrator + skills + references) pattern.

If you want to **evaluate the lab against production**:

- `../../copilot-skills-lab/migration/mapping.md` — existing file → proposed equivalent.
- `../../copilot-skills-lab/migration/comparison.md` — side-by-side evaluation.
- `../../copilot-skills-lab/migration/recommendations.md` — Keep / Convert / Merge / Do Not Migrate / Sequence.

If you want to **see the current initiative's status**:

- `TASKS.md` for the checklist.
- `PROGRESS.md` for the log.
- `IMPLEMENTATION.md` for the detailed inventory.
- `RISKS.md` for open concerns and compatibility caveats.

If you want the **source task description**:

- `../../task.md` (at the repository root) — the original specification for this initiative.

## Not the same as existing `docs/`

The existing `docs/` subfolder (one level up) tracks earlier token-optimization and feature initiatives (passes 1–5 on 2026-10-07). This subfolder is a separate namespace for the skills experiment. Nothing in the earlier initiative tracking was modified.

## Status

Initiative complete as of 2026-10-08. All deliverables shipped (verifiable in `IMPLEMENTATION.md`). Nothing in the production implementation changed.

Next step is user-driven: decide whether to adopt any portion of the lab per `../../copilot-skills-lab/migration/recommendations.md`.
