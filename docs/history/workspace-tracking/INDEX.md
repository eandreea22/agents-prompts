# Index: workspace tracking archive

> **Archived 2026-12-09.** Pre-restructure project tracking from the local development workspace that preceded this repository. The 12 documents below are kept unchanged as a record; their paths (`simple-agents/`, `copilot-skills-lab/`, `agents-prompts/`-relative paths, `project_description.md`) no longer exist, and links leaving this folder no longer resolve.

These files tracked the design of the Copilot-facing deliverables while the work lived in a separate local workspace. Treat every path, status, task number and file count in them as true when written, not now. For the current state read the root [`README.md`](../../../README.md), [`architecture.md`](../../../architecture.md) and [`GUIDE.md`](../../../GUIDE.md).

## The 12 documents

| File | What it is | Superseded by |
|---|---|---|
| [`ANALYSIS.md`](ANALYSIS.md) | Inventory of the old workspace plus findings F-001..F-039 with evidence labels. | Not superseded; historical record only. |
| [`ARCHITECTURE.md`](ARCHITECTURE.md) | Target design and shared contract for the Copilot-facing deliverables (D-013), with constraints and risks. | Yes, by the root [`architecture.md`](../../../architecture.md). |
| [`COPILOT_FORMATS.md`](COPILOT_FORMATS.md) | Which Copilot customization mechanisms the corporate runtime supports, verified against VS Code 1.108.2 / Copilot Chat 0.36.2. | Yes, by [`docs/research.md`](../../research.md). |
| [`CORPORATE_ENVIRONMENT.md`](CORPORATE_ENVIRONMENT.md) | How the deliverables reach and run in the corporate VS Code, connecting the version and format facts. | Yes, by the setup and verification sections of the root [`README.md`](../../../README.md), on the facts in [`docs/research.md`](../../research.md). |
| [`DECISIONS.md`](DECISIONS.md) | Decision records D-001..D-019 (status, scope, rationale), including the three-label evidence scale. | Not superseded; historical record of why the earlier design was shaped that way. |
| [`PLAN.md`](PLAN.md) | Phases PH-1..PH-7, milestones M-1..M-5 and exit criteria for the earlier mission. | Not superseded; forward-looking work is now in [`docs/improvements-plan.md`](../../improvements-plan.md). |
| [`PROGRESS.md`](PROGRESS.md) | Dated status log and dashboard for that mission. | Not superseded; historical record only. |
| [`README.md`](README.md) | Index and update protocol for the old `docs/` folder. | Yes for navigation, by the root [`README.md`](../../../README.md) and [`docs/history/README.md`](../README.md). |
| [`SOURCE_RETRIEVAL.md`](SOURCE_RETRIEVAL.md) | How mainframe artifacts and business documents enter the workspace (raw source, documents converted only). | Yes, by [`shared/references/workspace-inputs.md`](../../../shared/references/workspace-inputs.md). |
| [`TASKS.md`](TASKS.md) | Task list T-001..T-032 with status, priority, dependencies and acceptance criteria. | Not superseded; historical record only. |
| [`TRACEABILITY.md`](TRACEABILITY.md) | Provenance and citation standard, design master of the former runtime `traceability.instructions.md`. | Yes, by [`shared/references/evidence-rules.md`](../../../shared/references/evidence-rules.md) and [`.github/skills/documentation-generation/references/provenance.md`](../../../.github/skills/documentation-generation/references/provenance.md). |
| [`WORKFLOW_GUIDE.md`](WORKFLOW_GUIDE.md) | The end-to-end analysis loop mapped to the files carrying each step and to the success criteria. | Yes, by the root [`GUIDE.md`](../../../GUIDE.md) and [`architecture.md`](../../../architecture.md). |

## Reading these documents

- Do not update them to the current layout; their value is the record of what was analyzed and decided.
- Links inside them to `../project_description.md` and to `agents-prompts/...` are dead by design: those files stayed outside this repository or were restructured.
- New work is documented in the current files at the repository root and in [`docs/`](../../), not here.
