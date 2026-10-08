# Glossary

Repository-wide reference. Terms used across the lab and the production implementation. Short definitions with cross-links.

## Agents and skills

- **Agent** — a Copilot persona defined in a `*.agent.md` file. Carries a workflow and responds to prompts that select it. The production approach has one agent (`cobol-analyst`); the lab has a thin orchestrator (`orchestrator`).
- **Prompt** — a Copilot Chat slash command, defined in a `*.prompt.md` file. Thin in both patterns; the production prompts carry task-specific steps, the lab prompts carry only entry-skill selection.
- **Skill** — in the lab, a self-contained workflow module (`SKILL.md` + `references/` + `templates/` + `examples/`). The production approach has no "skills"; its workflow is in the agent file.
- **Instruction file** — Markdown attached to Copilot requests as context (`*.instructions.md`). Carries rules, templates, and domain checklists.
- **Reference** — in the lab, lazy-loaded knowledge inside a skill or in `shared/`. In the production approach, the corresponding content lives in `simple-agents/.github/instructions/`.
- **Template** — reusable output structure. In the lab under `templates/`; in production under `simple-agents/.github/instructions/analysis-output.instructions.md` and `project-output.instructions.md`.

## Evidence model

- **Confirmed** — directly evidenced in raw source read during this run; citation required.
- **Inference** — reasoned from evidence, from documentation, from an earlier analysis, or from a user statement. Carries a 0–100 confidence score.
- **Unknown** — not determinable. Comes as `Unknown (not analyzed)` or `Unknown (assumed: ...)`.
- See `../shared/references/evidence-rules.md`.

## Output artifacts

- **`analysis-index.md`** — the index file. One per analysis set. Holds request/scope, mode, summary, impact classification, findings, Sources (provenance), traceability, `Required next:`, version history.
- **`programs/<MEMBER>.md`** — per-program analysis. Uses the per-program template.
- **`jobs/<JOB>.md`** — per-job analysis.
- **Project set** — the `01`–`07` files produced by `/project-analysis` and `/log-anomaly`: overview, analysis, implementation plan, tasks, progress, open questions, anomalies.
- **`Required next:`** — the block listing missing artifacts/decisions, split into Blocking and Non-blocking. See `../shared/templates/required-next-format.md`.
- **Finding format** — the five-field structure for significant findings. See `../shared/templates/finding-format.md`.

## IDs (project set)

- **`REQ-nn`** — requirement. `REQ-01` is the change itself.
- **`Q-nn`** — open question.
- **`TSK-nn`** — task.
- **`ANO-nnn`** — anomaly.

Never renumbered, never deleted. Transition to `Answered` / `Obsolete` / `Done` / `Closed` / `Rejected`.

## Workflow states

- **Full mode** — documentation and relevant source are sufficiently available.
- **Partial mode** — documentation or source is incomplete. Analysis continues with limited scope and lower confidence.
- **Status terms** (never interchanged): `Implemented`, `Reviewed`, `Compiled`, `Tested`, `Production validated`.
- **Phase** (project set): `Analysis`, `Development`, `Testing`, `Closed`.
- **Anomaly status**: `New` → `Analyzing` → `Fix proposed` → `Awaiting retest` → `Closed`; any status → `Rejected` with a reason.
- **Severity**: `Blocking`, `Major`, `Minor`, `Cosmetic`.

## Mainframe terms

See `../shared/terminology/mainframe-glossary.md` for domain-specific terms: COBOL constructs, JCL constructs, data stores (sequential, PDS, VSAM), DB2, CICS, MQ.

## Workspace

- **Local folder** — a directory containing raw source files, typically `programs/`.
- **Zowe data-set folder** — a workspace folder added via Zowe Explorer's "Add to Workspace". Display name format `[QUALIFIER]DATASET.NAME` (e.g., `[SDEV]HLQ.SRC.COBOL`). Content read via `listDirectory` + `readFile`.
- **`documents/`** — folder for business documents converted to Markdown.
- **`analysis/`** — folder where analysis outputs are written.

## Phrases

- **`To be confirmed`** — accompanies an Unknown value needing user confirmation.
- **`Not validated in the current environment.`** — closes any recommendation or behavior claim that was not validated.
- **`Original not checked - To be confirmed`** — accompanies a Confirmed-for-the-Markdown statement where source fidelity against the mainframe original has not been verified.
