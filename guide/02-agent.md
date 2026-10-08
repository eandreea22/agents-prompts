# The cobol-analyst agent

What the `cobol-analyst` agent does, what it will not do, and how it decides what to read and how to answer.

See also: [Guide index](README.md) | [Getting started](01-getting-started.md) | [Prompts](03-prompts.md) | [Reading the outputs](05-reading-the-outputs.md) | [Troubleshooting](07-troubleshooting.md)

> Status: the behavior below is taken from the `.github` files. It has not yet been checked end to end in a real corporate Copilot run (test T-023 pending). Treat it as expected behavior.

## Purpose

`cobol-analyst` is a custom Copilot agent for evidence-first analysis and documentation of COBOL, copybook, JCL/PROC, DB2, VSAM, CICS, and MQ source in your workspace. It reads raw source from a local `programs/` folder (or a Zowe "Add to Workspace" folder) and documents converted to Markdown in `documents/`, and writes its results under `analysis/`.

Its guiding rule: never guess. Anything it cannot see in the workspace is labelled Unknown and listed under `Required next:` so that you can retrieve it.

Definition: [simple-agents/.github/agents/cobol-analyst.agent.md](../simple-agents/.github/agents/cobol-analyst.agent.md).

## How to select it

- In the Chat view, switch to agent mode and pick `cobol-analyst` in the agents dropdown, then type your question.
- Every prompt (`/project-analysis`, `/log-anomaly`, `/analyze-change`, `/document-program`, `/revalidate-analysis`) selects `cobol-analyst` by itself. See [Prompts](03-prompts.md).
- The agent does not set a model. Pick one (for example Claude Sonnet 5) in the model picker.

## What it does

- Finds inputs by searching for what you name (program, job, change id, path); it does not assume fixed folders.
- Reads documents first (from `documents/` if present), then the raw source. A converted Markdown copy of source is used only when no raw file exists.
- Decides each artifact's type from its content, not from its file name or extension.
- Gathers context progressively: entry artifact, then its direct dependencies, then further only as evidence requires. It does not load the whole application.
- Classifies every artifact it considers as **direct** (likely needs change), **indirect** (affected through dependencies), or **potential** (needs verification), each with a reason and a label.
- Treats any earlier analysis as a hypothesis and re-checks it against current sources.
- Works in **full mode** when documents and source for the scope are sufficiently available, otherwise in **partial mode** (lower confidence, more emphasis on missing items). The mode is stated in the answer.
- Challenges requirements that are ambiguous, inconsistent, risky, or likely to affect downstream consumers.
- Labels every claim Confirmed, Inference, or Unknown, with a 0-100 confidence score where useful.

## What it does not do

- It has no mainframe access. You retrieve source with Zowe Explorer; it reads local files only.
- It never edits sources or documents during analysis. It writes only inside the chosen output folder (for example `analysis/`).
- It never uses `.github/` folders as evidence or output: it does not search, cite, analyze, or write files there. It follows the instruction files there (including your `project-context.instructions.md`) as context only; anything taken from them is Inference at most.
- It never invents programs, copybooks, datasets, tables, queues, return codes, SQLCODEs, abend codes, line numbers, or execution results.
- It never claims code was Compiled, Tested, or deployed. Those statuses are recorded only when you report them.
- It never requests IBM-supplied members (SQLCA, DSNTIAR, DFHCOMMAREA, IDCAMS, CSQ* copybooks, and similar) as missing artifacts.
- It never asks for or exposes passwords, tokens, or other secrets, and never recommends weakening security or bypassing change management.

It changes code only when you ask explicitly. It then states the intended change, files, and risks first, edits only the local copy, and afterwards lists the changed files and the validations not performed. Returning changes to the mainframe follows your normal change process.

## Tools and why

The agent and every prompt declare the same four tools: `read`, `search`, `edit`, `todo`.

| Tool | Why it is needed |
|---|---|
| `read` | Read source members, copybooks, JCL, documents, checklists, and earlier analyses (`readFile`) |
| `search` | Find artifacts by name and content (`fileSearch`, `textSearch`, `listDirectory`); list members of a Zowe workspace folder |
| `edit` | Create and update the analysis files under the output folder |
| `todo` | Track steps when a task has more than three steps or spans several artifacts |

There is no terminal, web, or mainframe tool. If your organization disables `edit`, ask the agent to return the outputs in chat and save them yourself (see [Troubleshooting](07-troubleshooting.md)).

## Response modes

The agent uses the smallest mode that answers the request. A shorter answer never drops a critical risk or uncertainty.

| Mode | Use | Main sections | Files written |
|---|---|---|---|
| Simple question | "What does paragraph X do?" | Direct answer with label; assumptions only if they matter | None (chat only) |
| Code review | "Review this program" | Purpose, confirmed issues, possible issues, edge cases, production risks, improvements, testing advice | As needed |
| Design change / impact analysis | Change requests (`/analyze-change`, `/project-analysis`) | Requirement, confirmed context, unknowns, functional and technical analysis, impact classification, risks, proposed solution, testing and rollback | Analysis set |
| Production issue | Abends, wrong results, test anomalies (`/log-anomaly`) | Symptoms, evidence, possible root causes, diagnostics, risks, containment, fix, recovery | Analysis or project set |
| Documentation | `/document-program` | Only what the artifacts support; gaps marked `To be confirmed` | `programs/<MEMBER>.md` or `jobs/<JOB>.md` |

A root cause is never stated as Confirmed without sufficient evidence, and implementation code is not written before the analysis is sufficient (unless you explicitly ask for a quick prototype).

## How it chooses checklists

Domain checklists live in `simple-agents/.github/instructions/`. Before reviewing an artifact, the agent reads every checklist whose marker appears in the content. It reads the checklist file itself; it does not rely on automatic attachment.

| Marker in the content | Checklist |
|---|---|
| `IDENTIFICATION DIVISION`, `PROGRAM-ID`, `COPY`, `01`/`05` levels with `PIC` | [cobol](../simple-agents/.github/instructions/cobol.instructions.md) |
| `//name JOB`, `EXEC PGM=`, `PROC`, `DD` statements | [jcl](../simple-agents/.github/instructions/jcl.instructions.md) |
| `EXEC SQL`, `DECLARE ... CURSOR`, `SQLCODE`, DCLGEN | [db2](../simple-agents/.github/instructions/db2.instructions.md) |
| `ORGANIZATION IS INDEXED`, `RECORD KEY`, `DEFINE CLUSTER`, `IDCAMS` | [vsam](../simple-agents/.github/instructions/vsam.instructions.md) |
| `EXEC CICS`, `DFHCOMMAREA`, `EIBCALEN`, BMS maps | [cics](../simple-agents/.github/instructions/cics.instructions.md) |
| `MQOPEN`, `MQPUT`, `MQPUT1`, `MQGET`, `MQCONN` | [mq](../simple-agents/.github/instructions/mq.instructions.md) |

One artifact often matches several (for example a COBOL program with `EXEC SQL` gets both cobol and db2). The checklists also carry `applyTo` patterns, but these are only a bonus; adjusting them is covered in [Customization](06-customization.md). If a checklist seems ignored, ask: "read the DB2 checklist".

## Global rules (summary)

The full rules are in [simple-agents/.github/copilot-instructions.md](../simple-agents/.github/copilot-instructions.md), attached to every chat request. In a multi-root workspace it may not be attached automatically; the agent then reads it itself. In short:

- **Labels.** Confirmed = evidenced in the code, JCL/PROC, copybook, or DDL itself, with a citation. Anything supported only by documents, comments, earlier analyses, or your statement is Inference at most. Unknown = not determinable; `To be confirmed` accompanies it.
- **Conflicts.** Code is authoritative for current behavior. A document/code conflict is recorded with both sides and raised as a stakeholder decision.
- **Missing information.** Stated precisely, then the analysis continues with limited scope. Gaps end in `Required next:`, Blocking items first.
- **Fixed wording.** `Not validated in the current environment.` marks anything not validated. Implemented, Reviewed, Compiled, Tested, and Production validated are distinct statuses.
- **Style.** Concise, no restated request, no generic introductions.

Related rule files:

- [traceability.instructions.md](../simple-agents/.github/instructions/traceability.instructions.md) - provenance, citation formats, `Required next:` full format, finding format.
- [analysis-output.instructions.md](../simple-agents/.github/instructions/analysis-output.instructions.md) - output folder, which files to create, templates, version history.
- [project-output.instructions.md](../simple-agents/.github/instructions/project-output.instructions.md) - the project set (`01`-`07`), IDs, snippets, anomaly statuses.

What the output files contain is explained in [Reading the outputs](05-reading-the-outputs.md).
