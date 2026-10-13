# simple-agents — the production Copilot approach

This folder is the **active home** of the GitHub Copilot customization for mainframe analysis in this repository. The `.github/` subfolder is what Copilot auto-discovers and loads when you add `simple-agents/` as a workspace folder root in VS Code.

Previously (before 2026-10-08) the Copilot files lived at the repo root as `.github/`. They were moved into this folder so that each architectural approach (`simple-agents/` and `copilot-skills-lab/`) is self-contained and so there is no duplication between a live `.github/` and a separate snapshot.

## What's inside

| Path | What it is |
|---|---|
| `.github/copilot-instructions.md` | Global rules attached to every Copilot request (evidence labels, no fabrication, security, style) |
| `.github/agents/cobol-analyst.agent.md` | The single analyst agent referenced by all five prompts |
| `.github/prompts/*.prompt.md` | The five Copilot Chat commands: `/analyze-change`, `/document-program`, `/project-analysis`, `/revalidate-analysis`, `/log-anomaly` |
| `.github/instructions/*.instructions.md` | Output structure (`analysis-output`, `project-output`, `traceability`), domain checklists (`cobol`, `jcl`, `db2`, `vsam`, `cics`, `mq`), French translation table |
| `GUIDE.md` | Detailed walkthrough of the "simple agents" architectural pattern |
| `README.md` | This file |

**17 Copilot files** inside `.github/`, plus two architectural documents.

## How to use

In VS Code, open a multi-root workspace that contains:

1. Your analysis folder (with `documents/`, `programs/`, `analysis/`).
2. The `simple-agents/` folder of this repo.

Copilot discovers `simple-agents/.github/` and attaches its contents. The `cobol-analyst` agent appears in the agent picker; the five slash commands become available in Copilot Chat.

**One rule set per window.** Add exactly one of `simple-agents/` or `copilot-skills-lab/` as a workspace folder per VS Code window; both together load two conflicting rule sets. The skills lab is opt-in: see [../copilot-skills-lab/README.md](../copilot-skills-lab/README.md) and [../copilot-skills-lab/ADDING-A-SKILL.md](../copilot-skills-lab/ADDING-A-SKILL.md).

See [../guide/01-getting-started.md](../guide/01-getting-started.md) for the full setup walkthrough.

## Where to go next

- **`GUIDE.md`** (this folder) — detailed walkthrough of the architectural pattern: how the one-agent-plus-prompts model works, strengths, weaknesses, when to prefer it.
- **`../copilot-skills-lab/`** — the experimental skills-based alternative, with its own `GUIDE.md` and migration docs for comparison.
- **`../docs/skills-experiment/`** — the initiative tracker that documents the skills-experiment evaluation.
- **`../docs/token-optimization/`** — the earlier optimization initiative.
- **`../guide/`** — the end-user documentation (how to use the prompts day-to-day) and the maintainer guide for evolving `.github/`.
