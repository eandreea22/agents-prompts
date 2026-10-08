# simple-agents — preserved snapshot of the current Copilot approach

This folder is a **snapshot** of the production Copilot customization that lives in `.github/`. It exists for one purpose: side-by-side comparison with the experimental `copilot-skills-lab/`.

## What's inside

| Path | What it is |
|---|---|
| `agents/cobol-analyst.agent.md` | The single analyst agent referenced by all five prompts |
| `prompts/*.prompt.md` | The five Copilot Chat commands: `/analyze-change`, `/document-program`, `/project-analysis`, `/revalidate-analysis`, `/log-anomaly` |
| `instructions/copilot-instructions.md` | Global rules attached to every Copilot request (evidence labels, no fabrication, security, style) |
| `instructions/*.instructions.md` | Output structure (`analysis-output`, `project-output`, `traceability`), domain checklists (`cobol`, `jcl`, `db2`, `vsam`, `cics`, `mq`), French translation table |

**17 files**, verbatim copies of the active files in `.github/` on the snapshot date.

## Important properties

- **This is not a working copy.** Copilot still loads from `.github/` only. Files here are not auto-attached, not referenced by anything, and have no effect on Copilot behavior.
- **Edits here do not propagate.** If you modify `.github/`, this snapshot stays frozen until re-captured.
- **No individual-file banner is added.** Treat the folder as the snapshot marker.

## When to use this folder

- To study the current approach as a baseline before evaluating the skills experiment.
- To hand a reviewer a stable, self-contained view of the production implementation at a point in time.
- To diff against `.github/` later and see what has drifted.

## Where to go next

- **`GUIDE.md`** (this folder) — detailed walkthrough of the "simple agents" architectural pattern: how the one-agent-plus-prompts model works, strengths, weaknesses, when to prefer it.
- **`../copilot-skills-lab/`** — the experimental skills-based alternative, with its own `GUIDE.md` for comparison.
- **`../docs/skills-experiment/`** — the task tracker, progress log, implementation notes, and migration mapping for this whole evaluation.
- **`../guide/`** — the existing end-user documentation for the production implementation (how to use the prompts day-to-day).

The production implementation in `.github/` is untouched by this evaluation and continues to work exactly as before.
