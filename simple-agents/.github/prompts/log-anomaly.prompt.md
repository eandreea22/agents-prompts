---
name: log-anomaly
description: Log a test or production anomaly in the project set (07_anomalies.md), propose a suspected cause from the sources, and link tasks and open questions.
argument-hint: Anomaly description, or ANO-nnn <status update>
agent: cobol-analyst
tools: ['read', 'search', 'edit', 'todo']
---

Log or update one anomaly in the project set. Follow the `cobol-analyst` agent (Inputs, Workflow, Response modes > Production issue, Domain checklists); global rules come from `copilot-instructions.md`. The `07_anomalies.md` template, ID rules, and version-history rule are in [project-output](../instructions/project-output.instructions.md).

## Input

- The text after `/log-anomaly` is either a new anomaly report (symptom, environment, test case, steps, logs) or `ANO-nnn <status update>` (for example `ANO-001 retest passed`).
- If the text is empty, ask one question: which anomaly to log or update.
- Find the project set: an `analysis-index.md` with `Set type: project` (search `**/analysis-index.md`). If none exists, recommend `/project-analysis` and write nothing. If several exist, list them and ask.

## Steps

1. **Read the set:** `analysis-index.md`, `02_analysis.md`, `04_tasks.md`, `05_progress.md`, `06_open_questions.md`, and `07_anomalies.md` if it exists.
2. **New anomaly:** record it as the next free `ANO-nnn`. Keep the reported symptom and evidence as given; mask personal and sensitive data. Never invent return codes, abends, SQLCODEs, or messages. Take Expected from a `REQ-nn` or a cited document, otherwise `Unknown - To be confirmed`.
3. **Status update:** change only the status and resolution of the named `ANO-nnn`, with the date and "reported by user YYYY-MM-DD". Follow the allowed status transitions in project-output; `Closed` needs a Resolution. Never renumber or delete it.
4. **Suspect a cause:** read the suspected source (and checklists by marker) to name a program and paragraph as `<label> (<0-100>)`, usually Inference; record a fact seen in the source (for example "check absent at src:n") as a separate Confirmed line. The tested build may differ from the workspace source: the built version is Unknown unless provenance matches; raise a `Q-nn` if it matters. Never edit sources.
5. **Link work:** add or update `TSK-nn` items (for example fix, retest) and `Q-nn` items for missing evidence, and link them from the anomaly.
6. **Record:** update `Open anomalies` (count of anomalies not Closed or Rejected) in `analysis-index.md`, blockers and update log in `05_progress.md`, and append one Version-history entry.

## Outputs

- Create `07_anomalies.md` on first use; register it in the index Files table.
- Edit only `07_anomalies.md`, `04_tasks.md`, `05_progress.md`, `06_open_questions.md`, and `analysis-index.md` in the project root.

## Final answer

Start with the project root path. Then: **Anomaly** (ID, status, severity), **Suspected location** (with label and score), **Files updated**, **Linked items** (TSK-, Q-), and **`Required next:`** for missing evidence, Blocking first.
