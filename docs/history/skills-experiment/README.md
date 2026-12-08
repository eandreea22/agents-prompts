# Skills-experiment initiative — overview

> **Archived 2026-12-08.** On 2026-12-08 the Agent Skills set moved to the repository root and `simple-agents/` was removed; it stays in git history.
> Paths named below, such as `simple-agents/...` and `copilot-skills-lab/...`, no longer exist. The body is kept unchanged as a record of the earlier initiative.

This folder tracks the **skills-based architecture experiment** performed on 2026-10-07/08. The initiative kept the production Copilot customization unchanged and added two parallel folders at the repository root. The layout has changed since then:

- **`../../simple-agents/`** — originally a verbatim snapshot (17 files + 2 docs). Since 09c275c it is the **production** folder: the Copilot files live in `simple-agents/.github/` and load when you add `simple-agents/` as a workspace folder.
- **`../../copilot-skills-lab/`** — the experimental skills-based alternative (49 files at the time). It is now an **opt-in** workspace folder with its own `.github/` (agent, prompts and `.github/skills/`), fixed in commit 13d605d on branch `fix/skills-lab`. See [copilot-skills-lab/README.md](../../copilot-skills-lab/README.md) to open it and [ADDING-A-SKILL.md](../../copilot-skills-lab/ADDING-A-SKILL.md) to extend it.

Add only one of the two folders per VS Code window; both together load two conflicting rule sets. Users of the old layout must now add `simple-agents/` instead of the repository root.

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

- [`task.md`](task.md) (in this folder) — the original specification for this initiative.

## Sibling initiative

The sibling folder [`../token-optimization/`](../token-optimization/README.md) tracks the earlier optimization passes (2026-10-07) on the production files. Nothing in that initiative's tracking was modified by the skills experiment.

## Status

Initiative complete as of 2026-10-08. All deliverables shipped (verifiable in `IMPLEMENTATION.md`). Nothing in the production rules changed during the initiative; the later layout move (09c275c) and the lab fixes (13d605d) are logged in `PROGRESS.md`.

Next step is user-driven: decide whether to adopt any portion of the lab per `../../copilot-skills-lab/migration/recommendations.md`.
