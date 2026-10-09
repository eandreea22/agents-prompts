# copilot-skills-lab

Experimental **skills-based** architecture for the mainframe-analysis Copilot customization in this repository. Isolated from the production implementation in `simple-agents/.github/`; nothing here is loaded by Copilot unless the user manually imports it.

The goal is to evaluate a modular skills + orchestrator pattern against the current monolithic agent + prompts pattern (snapshot in `../simple-agents/`).

## What's inside

| Path | What it is |
|---|---|
| `architecture.md` | Technical description of the skills pattern — how skills, references, templates, and the orchestrator fit together |
| `GUIDE.md` | Detailed architectural guide: progressive disclosure, separation of workflow from knowledge, strengths and weaknesses, when to prefer this approach |
| `.github/copilot-instructions.md` | Global rules attached to every request when this folder is a workspace root (lab-edition; references the shared/ files for detail) |
| `.github/agents/orchestrator.agent.md` | Thin agent that routes a request to the right skill(s) |
| `.github/prompts/` | Three Copilot Chat commands that select the orchestrator and pre-activate an entry skill |
| `skills/` | Five self-contained skill modules (COBOL, copybook, JCL, impact, documentation generation) |
| `shared/` | Cross-skill rules (evidence model, no-fabrication, security) and reusable formats |
| `references/` | Repository-wide knowledge: glossary, rule summaries, documentation standards |
| `migration/` | Mapping from existing files to proposed equivalents, side-by-side comparison, migration recommendations |

## Important properties

- **Not loaded by Copilot.** This lab lives outside `simple-agents/.github/`. Copilot continues to use the production files in `simple-agents/.github/` exclusively. The lab imposes zero overhead on day-to-day runs.
- **Not production-ready.** The orchestrator pattern depends on Copilot's ability to follow lazy-load instructions and route to child skill files. Behavior with a real Copilot agent has not been validated end-to-end.
- **Same output shape as the production approach.** Where the lab produces analysis files, it uses the same evidence model, `Required next:` format, and templates as `simple-agents/.github/`. This makes side-by-side comparison fair.

## Where to go next

- **`GUIDE.md`** — read this first for the architectural pattern and rationale.
- **`architecture.md`** — then this for the technical details (how skills interact, how progressive disclosure works, how the orchestrator decides).
- **`skills/cobol-analysis/SKILL.md`** — the clearest single example of a skill.
- **`migration/comparison.md`** — honest comparison with the production approach, including where production remains preferable.
- **`migration/recommendations.md`** — what to migrate, keep as-is, merge, and do not migrate.
- **`../simple-agents/GUIDE.md`** — the companion guide for the production approach.
- **`../docs/skills-experiment/`** — the task tracker, progress log, and implementation notes for this evaluation.
