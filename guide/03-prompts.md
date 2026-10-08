# Prompts

One section per prompt: what it is for, what to type, what it reads and writes, and what happens when you run it again.

See also: [Guide index](README.md) | [The agent](02-agent.md) | [Project workflow](04-project-workflow.md) | [Reading the outputs](05-reading-the-outputs.md) | [Troubleshooting](07-troubleshooting.md)

> Status: the behavior below is taken from the prompt files in `simple-agents/.github/prompts/`. It has not yet been checked end to end in a real corporate Copilot run (test T-023 pending). Treat it as expected behavior. Names in the examples (`CR-SYN-001`, `CUSTBAT`, `CUSTREC`, `CUSTJOB`, `TC-RPT-02`) are synthetic.

## How prompts work

- Type `/` in the Chat view and pick the prompt, then add your text on the same line. Each prompt selects `cobol-analyst` and the tools `read`, `search`, `edit`, `todo` by itself.
- If you type nothing after a prompt that needs input, it asks one question and waits.
- Each final answer starts with the output path, and ends with `Required next:` when something is missing (Blocking first).

## Which prompt do I use?

| Situation | Prompt |
|---|---|
| A new project or change with documents in `documents/`, to be followed through development and testing | `/project-analysis` |
| Answers written in `06_open_questions.md`, or new sources/documents for a project | `/project-analysis` (no text) |
| A test anomaly, or a status change of an existing anomaly | `/log-anomaly` |
| A one-off change request or impact analysis, without the full project set | `/analyze-change` |
| Technical documentation of one program or one job | `/document-program` |
| An existing analysis may be out of date (sources, documents, or requirements changed) | `/revalidate-analysis` |
| A quick question about the code | No prompt: ask `cobol-analyst` directly (chat answer, no files) |

## /project-analysis

- **Purpose:** full analysis of a project from `documents/` and the raw source, kept up to date over the project life. See [Project workflow](04-project-workflow.md).
- **Input:** project description (objective, change id, scope, constraints, or an output path). Empty text with an existing project set runs an update; empty text with no set makes it ask what the project is about.
- **Reads:** `documents/` (Markdown and plain text; other formats listed as `Unknown (not analyzed)`), other documents matching the change id or key terms, sources from `programs/`, then Zowe `zowe-ds` folders, then other raw files; earlier `analysis-index.md` sets.
- **Writes:** the project set in `analysis/` (or `analysis/<project-slug>/` if `analysis/` holds another project): `analysis-index.md` (`Set type: project`), `01_overview.md` to `06_open_questions.md` always, `programs/<MEMBER>.md` / `jobs/<JOB>.md` for direct-impact artifacts read in full, `diagrams.md` only with evidence. Never `07_anomalies.md`.
- **Re-run:** reads your answers in `06_open_questions.md` first, re-checks everything against current sources, keeps all `REQ-`, `Q-`, `TSK-`, `ANO-` IDs (marks items Answered, Obsolete, or Done), appends one version-history entry, and updates `05_progress.md`.
- **Examples:**
  - `/project-analysis CR-SYN-001 extend customer status code from 1 to 2 characters`
  - `/project-analysis` (update after answering questions)
- **Tips:** code proposals in `03_implementation_plan.md` are headed `Proposal - Not validated in the current environment.` and never change your sources. If sources are only in a Zowe virtual folder, search coverage is Unknown and it asks you to download them into `programs/`. Report Compiled or Tested yourself in the request; the agent never infers them.

## /log-anomaly

- **Purpose:** record a test or production anomaly in the project set, suggest a suspected cause from the source, and link tasks and questions.
- **Input:** a new anomaly report (symptom, environment, test case, steps, logs), or `ANO-nnn <status update>`.
- **Reads:** the project set (`analysis-index.md` with `Set type: project`, `02_analysis.md`, `04_tasks.md`, `05_progress.md`, `06_open_questions.md`, `07_anomalies.md`), plus the suspected source and its checklists. If no project set exists, it recommends `/project-analysis` and writes nothing.
- **Writes:** only `07_anomalies.md` (created on first use), `04_tasks.md`, `05_progress.md`, `06_open_questions.md`, and `analysis-index.md` (open-anomaly count, version history).
- **Status flow:** New -> Analyzing -> Fix proposed -> Awaiting retest -> Closed; a failed retest goes back to Analyzing; any status -> Rejected with a reason. Closed needs a Resolution and is recorded as `reported by user YYYY-MM-DD`.
- **Examples:**
  - `/log-anomaly Test case TC-RPT-02 in system test: the daily report shows new status 'S' instead of 'SD'. Evidence: ...`
  - `/log-anomaly ANO-001 fix delivered, awaiting retest`
  - `/log-anomaly ANO-001 retest passed`
- **Tips:** paste your real messages and codes; the agent never invents return codes, abends, or SQLCODEs and masks personal data. The suspected cause is usually Inference with a score; the tested build may differ from the workspace source, so it may raise a `Q-nn`.

## /analyze-change

- **Purpose:** change request, impact analysis, or pre-development analysis without the project set.
- **Input:** change description, change id, entry program or job, or a file path.
- **Reads:** documents (`documents/` first), the entry artifacts and their direct dependencies one level at a time, matching checklists, and earlier analyses of the subject.
- **Writes:** `analysis-index.md` in the output folder (a path you give, else an existing matching set, else `analysis/<slug>/`); `programs/<MEMBER>.md` / `jobs/<JOB>.md` for artifacts analyzed in depth; `impact.md` / `traceability.md` only when too long for the index; `implementation.md` / `tasks.md` only if you ask for them; `diagrams.md` only with evidence. If the matching index says `Set type: project`, it updates the project set instead.
- **Re-run:** updates the matching `analysis-index.md` set in place and appends a version-history entry. An earlier analysis in another format is never overwritten; a new set links to it.
- **Examples:**
  - `/analyze-change CR-SYN-001 extend customer status to 2 characters`
  - `/analyze-change impact of changing copybook CUSTREC, include implementation implications and a task breakdown`
- **Tips:** ask explicitly for implementation implications or tasks if you want them. For a full re-check of an older set, use `/revalidate-analysis`.

## /document-program

- **Purpose:** technical documentation of exactly one program or one job.
- **Input:** a program id, job name, or file path. Empty text or several names make it ask which single one.
- **Reads:** the artifact in full, its matching checklists, its direct dependencies only where needed to explain it (for example a copybook layout), callers found by text search, documentation about it, and existing documentation of it.
- **Writes:** `programs/<MEMBER>.md` (or `jobs/<JOB>.md`) and its registration in `analysis-index.md`. Nothing else unless you ask. If the artifact is not found, no file is written and you get `Required next:` for it.
- **Re-run:** updates the existing file in place, keeping content the current source still confirms.
- **Examples:** `/document-program CUSTBAT`, `/document-program CUSTJOB`, `/document-program programs/CUSTBAT.cbl`
- **Tips:** callers are only those found in the workspace; it says so. Dependencies are listed, not documented.

## /revalidate-analysis

- **Purpose:** re-check an earlier analysis after sources, documents, or requirements changed.
- **Input:** path to an `analysis-index.md`, a change id, or a program or job name; optionally what changed.
- **Reads:** the earlier analysis and the files it lists, every cited source again (comparing retrieval dates and version markers), new documents and previously missing items now available.
- **Writes:** updates the set in place: sources table, mode, findings, `Required next:`, a revalidation summary, and one version-history entry. A non-index earlier analysis is not overwritten; a new linked set is created. In a project set it also re-checks the snippets in `03_implementation_plan.md` and open `Q-` and `ANO-` items.
- **Result classes:** still confirmed, partly confirmed, changed, unsupported, obsolete (with counts). Nothing is deleted silently.
- **Examples:**
  - `/revalidate-analysis analysis/cr-syn-001/analysis-index.md - CUSTBAT downloaded again after a fix`
  - `/revalidate-analysis CR-SYN-001 new version of the specification in documents/`
- **Tips:** if none exists, it says so and recommends `/analyze-change`. For a project set, `/project-analysis` with no text is the routine update; use `/revalidate-analysis` for a deliberate full re-check.

## General tips

- Download sources into `programs/` before running (see [Getting started](01-getting-started.md)); a Zowe virtual folder gives incomplete search.
- Work through `Required next:` Blocking items first, then run the same prompt again.
- If a prompt does not appear or runs with another agent, see [Troubleshooting](07-troubleshooting.md).
