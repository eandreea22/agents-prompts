# Shared terminology — mainframe glossary

Short definitions of mainframe and workspace terms used across skills. Reference-only: skills do not need to read this unless an uncommon term appears in a user request.

## Programming artifacts

- **COBOL program** — procedural program with `IDENTIFICATION DIVISION`, `ENVIRONMENT DIVISION`, `DATA DIVISION`, `PROCEDURE DIVISION`. Identified by `PROGRAM-ID`.
- **Copybook** — reusable record layout or paragraph fragment, included via `COPY <name>`.
- **FD (File Definition)** — in `FILE SECTION`; names the file and its record structure.
- **Working-storage** — data items persisting for the program's lifetime.
- **Linkage section** — parameters passed from a caller.
- **Static CALL** — `CALL 'LITNAME'`. Resolution is at link-edit time; target is a specific module.
- **Dynamic CALL** — `CALL variable`. Resolution is at run time; target may vary.

## Job control

- **JCL** — Job Control Language. Scripts that describe batch execution: steps, programs, datasets, conditions.
- **PROC** — a reusable JCL procedure, invoked by `EXEC PROC=`.
- **Step** — one `//stepname EXEC` in a JCL job.
- **DD statement** — Data Definition. Associates a program's logical file (DD name) with a physical dataset.
- **GDG** — Generation Data Group. A versioned dataset family addressed by generation (`(+1)`, `(0)`, `(-1)`).
- **Symbolic** — a JCL variable substituted at run time (e.g., `&DATE`).
- **Condition code** — step return value. Controls downstream step execution via `COND=` or `IF/THEN/ELSE/ENDIF`.
- **Abend** — abnormal end. System abends are `S0C7`, `S806`, etc.; user abends are `U<nnnn>`.

## Data stores

- **Sequential dataset** — read/written start-to-end.
- **PDS / PDSE** — Partitioned Data Set. Container of members (programs, copybooks, JCL, etc.).
- **VSAM KSDS** — Key-Sequenced Dataset. Records indexed by key.
- **VSAM ESDS** — Entry-Sequenced Dataset. Records in insertion order.
- **VSAM RRDS** — Relative-Record Dataset. Records by relative number.
- **Alternate index** — secondary index on a VSAM file.

## DB2

- **DBRM / plan / package** — compiled SQL artifacts bound into DB2 for execution.
- **DCLGEN** — Declaration Generator; produces a COBOL copybook from a DB2 table definition.
- **SQLCODE** — the status returned by every embedded SQL call. 0 = success, +100 = not found, negative = error.
- **Cursor** — named iteration over an SQL result set.
- **Unit of work** — the span between commits, bounded by `COMMIT` or `ROLLBACK`.

## CICS

- **Transaction** — a CICS invocation unit, identified by a 4-character ID.
- **LINK / XCTL** — synchronous program invocation. LINK returns; XCTL does not.
- **COMMAREA** — Communication Area. Byte buffer passed between CICS programs.
- **BMS map** — Basic Mapping Support; defines a terminal screen layout.
- **Syncpoint** — explicit commit point in CICS, typically `EXEC CICS SYNCPOINT`.

## MQ

- **Queue manager (QM)** — the MQ server instance.
- **Queue** — persistent or non-persistent message holder.
- **MQOPEN / MQPUT / MQGET / MQCLOSE** — the primary verbs.
- **Correlation ID** — bytes used to match a reply to its request.
- **Poison message** — message that cannot be processed and is backed out repeatedly; typically routed to a dead-letter queue after N retries.

## Zowe and workspace

- **Zowe Explorer** — VS Code extension that connects to z/OS. Can download members locally or add a data-set folder to the workspace.
- **Zowe data-set folder** — a workspace folder added via Zowe Explorer "Add to Workspace" (`zowe-ds` scheme). Display name `[QUALIFIER]DATASET.NAME` (e.g., `[SDEV]HLQ.SRC.COBOL`). Read via `listDirectory` + `readFile`; search coverage there is Unknown. See `shared/references/workspace-inputs.md`.
- **`documents/`** — usual folder for business documents converted to Markdown.
- **`analysis/`** — usual folder where documentation-generation writes analysis files.
- **Workspace** — VS Code's multi-root view. The analysis folder plus the Copilot customization folder, used as separate workspace roots.

## Building blocks

- **Agent** — a Copilot persona in a `*.agent.md` file. This repository has one thin router agent, `orchestrator`.
- **Prompt** — a Copilot Chat slash command in a `*.prompt.md` file. Selects the agent and the entry skill.
- **Skill** — a workflow module under `.github/skills/<name>/` (`SKILL.md` + optional `references/`, `templates/`, `examples/`).
- **Shared reference** — a rule used by two or more skills, kept once under `shared/` and read on demand.

## Evidence model

- **Confirmed / Inference / Unknown** — the three labels, with an optional 0-100 confidence score. Definitions in `shared/references/evidence-rules.md`.
- **Full mode** — documentation and relevant source are sufficiently available.
- **Partial mode** — documentation or source is incomplete; analysis continues with limited scope and lower confidence.
- **Status terms** (never interchanged): `Implemented`, `Reviewed`, `Compiled`, `Tested`, `Production validated`.

## Output artifacts

- **`analysis-index.md`** — one per analysis set: request and scope, mode, summary, impact classification, findings, Sources, traceability, `Required next:`, version history.
- **`programs/<MEMBER>.md`, `copybooks/<MEMBER>.md`, `jobs/<JOB>.md`** — per-artifact analysis files.
- **Project set** — the `01`-`06` files: overview, analysis, implementation plan, tasks, progress, open questions. Marked `Set type: project` in `analysis-index.md`. File list in `.github/skills/documentation-generation/references/output-structure.md`.
- **`Required next:`** — missing artifacts and decisions, Blocking then Non-blocking, with `Status: Open` only. Format in `shared/templates/required-next-format.md`.
- **`resolved-questions.md`** — the register of questions that have left the open register, in the same folder as the index. Unnumbered on purpose: it is not part of the mandatory `01`-`06` set, and it is created only when the first item is resolved.
- **`Language:`** — the `en | fr` task-language field recorded in the index `## Mode and status` block and in `01_overview.md`, so a later run inherits it. Rule in `.github/copilot-instructions.md`, vocabulary in `shared/references/language.md`.
- **Finding format** — the five-field structure for significant findings. See `shared/templates/finding-format.md`.

## Project-set IDs and states

- **IDs:** `REQ-nn` (requirement; `REQ-01` is the change itself), `Q-nn` (open question), `TSK-nn` (task), `ANO-nnn` (anomaly; reserved in the convention — no skill in this repository writes an anomaly register). A retro document set adds `DOC-nn` (document), `CE-nnn` (consolidated entry) and `CON-nn` (disagreement between documents). Never renumbered, never reused, never deleted.
- **`Q-nn`** — an open question. Its number is never renumbered and never reused: a new question takes the next free number, never that of a resolved one. When the question is answered or becomes obsolete it is not deleted; the whole item moves verbatim out of the open register into `resolved-questions.md`. Format in `shared/templates/required-next-format.md`.
- **Phase:** `Analysis`, `Development`, `Testing`, `Closed`.
- **Anomaly status:** `New` -> `Analyzing` -> `Fix proposed` -> `Awaiting retest` -> `Closed`; any status -> `Rejected` with a reason.
- **Severity:** `Blocking`, `Major`, `Minor`, `Cosmetic`.

## Fixed phrases

- **`To be confirmed`** — accompanies an Unknown value needing confirmation.
- **`Not validated in the current environment.`** — closes any recommendation or behavior claim not validated.
- **`Original not checked - To be confirmed`** — accompanies a statement confirmed only in a Markdown copy of source.
