# Project docs

> **Archived 2026-12-09.** Pre-restructure project tracking from the local development workspace, superseded by the current repository documentation.
> Paths named below, such as `simple-agents/...`, `copilot-skills-lab/...` and `agents-prompts/`-relative paths, no longer exist, and links outside this folder no longer resolve. The body is kept unchanged as a record.

Tracking and analysis documents for this workspace. The authoritative mission, rules, and success criteria are in [project_description.md](../project_description.md); these files track execution against it and do not restate its policy.

## Files

### Tracking

| File | Purpose | Update when |
|---|---|---|
| [PLAN.md](PLAN.md) | Phases PH-1..PH-7, milestones, SC-1..SC-8 coverage, corporate environment, scope, open inputs | A phase or milestone changes, scope changes, an open input is resolved |
| [TASKS.md](TASKS.md) | Task backlog (`T-nnn`) with phase, status, dependencies, acceptance | A task is added, started, blocked, or finished |
| [PROGRESS.md](PROGRESS.md) | Status dashboard and dated log (newest first) | After any work session that changes task status |
| [ANALYSIS.md](ANALYSIS.md) | Inventory, current architecture, findings (`F-nnn`), preserve list, gap analysis | A defect, contradiction, or risk is found or resolved |
| [DECISIONS.md](DECISIONS.md) | Decision records (`D-nnn`) | A meaningful choice is proposed, accepted, or superseded |

### Design and reference

| File | Purpose | Update when |
|---|---|---|
| [COPILOT_FORMATS.md](COPILOT_FORMATS.md) | Verified Copilot customization formats, frontmatter fields, settings, and tool ids for VS Code 1.108.2 / Copilot Chat 0.36.2, with sources | The corporate VS Code or Copilot Chat version changes, or a format is re-verified |
| [ARCHITECTURE.md](ARCHITECTURE.md) | Target design of the Copilot deliverables in `agents-prompts/`: file map, budgets, `applyTo` patterns, runtime interaction, preserve-list ownership, open risks R-1..R-11 (D-013, D-016) | A Copilot file is added, renamed, or changes responsibility; a risk changes status |
| [TRACEABILITY.md](TRACEABILITY.md) | Provenance and traceability standard; design master of `agents-prompts/.github/instructions/traceability.instructions.md` | The standard changes (mirror the runtime copy in the same session) |
| [CORPORATE_ENVIRONMENT.md](CORPORATE_ENVIRONMENT.md) | How the deliverables reach and run in the corporate VS Code; constraints and open items | The workspace layout, versions, or policy information change |
| [SOURCE_RETRIEVAL.md](SOURCE_RETRIEVAL.md) | Zowe retrieval of raw source (D-015, D-018), documents-only conversion, converter assumptions | Zowe or converter behavior is observed, or the retrieval step changes |
| [WORKFLOW_GUIDE.md](WORKFLOW_GUIDE.md) | End-to-end analysis loop mapped to the owning Copilot files and SC-1..SC-8 | The workflow or file ownership changes |

The developer-facing guide is `agents-prompts/README.md`, with the user guides in `agents-prompts/guide/` (T-032); neither is in `docs/`, because they ship with the Copilot files.

### Samples

[samples/](../samples/README.md) holds the synthetic test workspace (T-018, T-030, D-010): raw COBOL, copybooks, and JCL in `programs/` and `zowe-sim/`, documents in `documents/` (including the change request), legacy stand-in Markdown, an earlier analysis, and test anomaly reports. `samples/README.md` is the answer key for the dry run. Never give it to the agent under test.

## Conventions

- IDs: `PH-n` phase, `M-n` milestone, `T-nnn` task, `D-nnn` decision, `F-nnn` finding, `SC-n` success criterion, `R-n` architecture risk, `P-n` planted sample condition, `TC-n` project-mode test case (samples answer key). IDs are never reused.
- Claims use three evidence labels: Confirmed, Inference, Unknown, with an optional 0-100 confidence score. This overrides the six labels in [project_description.md](../project_description.md#evidence-standard) by explicit user decision; definitions and the mapping of old labels are in [D-005](DECISIONS.md#d-005-three-evidence-labels-plus-a-0-100-confidence-scale).
- Source references use `file:line` only when the line was checked. Otherwise give the file or section without a line number.
- English, LF line endings, relative links.

## Update protocol

1. **Task finished or status changed:** update its row in [TASKS.md](TASKS.md), then add a dated entry to [PROGRESS.md](PROGRESS.md) and refresh the dashboard.
2. **Choice made:** add or update a record in [DECISIONS.md](DECISIONS.md) and reference its `D-nnn` from the affected tasks.
3. **New defect or risk:** add an `F-nnn` row to [ANALYSIS.md](ANALYSIS.md) and link it to a task (create one if needed).
4. **Phase or scope change:** update [PLAN.md](PLAN.md).
5. **Copilot file or traceability change:** update [ARCHITECTURE.md](ARCHITECTURE.md) if the contract changes, and keep [TRACEABILITY.md](TRACEABILITY.md) and its runtime copy in sync.

Do not log progress in [CLAUDE.md](../CLAUDE.md).
