# COBOL analyst for GitHub Copilot

> **New here? Start with the [user guides](guide/README.md)**: getting started, the agent, the prompts, the project workflow, reading the outputs, customization, and troubleshooting. This README is the short reference.

## 1. What this is

This repository holds GitHub Copilot customization files for evidence-based analysis and documentation of COBOL, copybook, JCL, DB2, VSAM, CICS, and MQ artifacts. You bring the source into the workspace with Zowe Explorer as raw files (no conversion), convert only business documents to Markdown, and ask the `cobol-analyst` agent or one of five prompts to analyze them. The agent never guesses missing artifacts; it lists them under `Required next:` so that you can retrieve them.

## 2. Prerequisites

- VS Code 1.108.2 or later, with GitHub Copilot Chat 0.36.2 or later and agent mode available.
- Zowe Explorer, configured for your mainframe access (3.5.0 or later for **Download All Members...**).
- The existing converter, for business documents only (Word, PDF, and similar into Markdown). Source code is not converted.
- A local analysis folder that will hold `documents/` (converted documents), `programs/` (raw source), and the `analysis/` outputs.

## 3. Setup

**Primary: multi-root workspace.** Clone this repository once. In VS Code, open your analysis folder, then run **File > Add Folder to Workspace...** and add the `agents-prompts/simple-agents` folder (not the repo root). Save the workspace (**File > Save Workspace As...**) so you can reopen it. VS Code discovers `.github/` at the root of each workspace folder, so with `simple-agents/` added the agent, prompts, and instructions load without copying, and `git pull` keeps them current.

**One rule set per window.** Add exactly one of `simple-agents/` or `copilot-skills-lab/` as a workspace folder per VS Code window; both together load two conflicting rule sets. The skills lab is opt-in and experimental: see [copilot-skills-lab/README.md](copilot-skills-lab/README.md) to open it and [copilot-skills-lab/ADDING-A-SKILL.md](copilot-skills-lab/ADDING-A-SKILL.md) to extend it.

**Fallback: copy.** If the multi-root setup does not load the instructions (see section 10), copy the `simple-agents/.github/` folder of this repository to the root of your analysis folder (so it sits there as `.github/`). Copies do not update themselves: copy again after every `git pull`.

**Workspace trust.** Trust the workspace when VS Code asks (**Manage Workspace Trust**). Several chat settings are ignored in an untrusted workspace.

## 4. Verify setup

Open the Chat view and check:

1. The agents dropdown lists `cobol-analyst`.
2. Typing `/` lists `analyze-change`, `document-program`, `log-anomaly`, `project-analysis`, and `revalidate-analysis`.
3. With `cobol-analyst` selected, the tool picker (**Configure Tools**) shows `read`, `search`, `edit`, and `todo` as enabled.
4. After you send a message, the **References** list of the answer includes `copilot-instructions.md`. In a multi-root workspace it may not be attached automatically; the agent then reads it itself, and you can also attach it manually (**Add Context** > `copilot-instructions.md`).

If a check fails, see section 10.

## 5. Daily flow

1. **Retrieve.** Bring the starting artifacts into a local `programs/` folder as raw source: the program, job, or copybook named in the change, for example member `MEMBER` from `HLQ.SRC.COBOL(MEMBER)`. Recommended: in Zowe Explorer (3.5.0 or later) right-click the data set, choose **Download All Members...**, untick **Generate Directory Structure**, set **Override File Extension** (for example `cbl`, `cpy`, `jcl`), and pick `programs/`. Before 3.5.0, open the member and use **File > Save As**. A data set added with **Add to Workspace** (Zowe Explorer 3.1.0 or later) also works, but search in such a virtual folder may be incomplete, so the agent then asks you to download locally. Do not use the Zowe CLI. Note the dataset, member, and retrieval date; the agent asks for them in its provenance table. Raw source is authoritative and lets the agent cite `src:` lines; do not convert source to Markdown.
2. **Convert documents into `documents/`.** Convert business documents (specifications, test plans) to Markdown with the existing converter and keep them in a `documents/` folder. The agent reads Markdown and plain text; it lists other formats as not analyzed.
3. **Run.** Select `cobol-analyst` in the agents dropdown and ask a question, or run one of the prompts in section 6 with a short description, for example `/analyze-change CR-123 extend customer status to 2 characters`. Each prompt selects `cobol-analyst` by itself. Pick the model in the model picker; the files do not set one.
4. **Read the answer.** The first line states where outputs are written. The answer separates Confirmed facts from Inference and Unknown, and ends with `Required next:` when something is missing.
5. **Handle `Required next:`.** Items are split into `Blocking` (the conclusion cannot be reached without them) and `Non-blocking` (they improve confidence). Each item names the artifact type and name, the reason, what it is needed to determine, where to retrieve it if visible, and a suggested owner. Retrieve the Blocking items through Zowe into `programs/` and run the same prompt again. Route documentation and stakeholder questions to the named owner. If a library is shown as `Unknown - To be confirmed`, find it yourself; the agent does not invent dataset names.
6. **Iterate.** On the next run the agent finds the existing `analysis-index.md`, updates it, and appends a version-history entry. Repeat until no Blocking items remain or you accept a partial analysis.
7. **Later.** When sources, documents, or requirements change, run `/revalidate-analysis` on the existing analysis.

The agent has no mainframe access. It reads and writes local files only. It changes code only when you ask explicitly, and then it lists the changed files and the validations not performed. Returning changes to the mainframe follows your normal change process.

## 6. Prompts

| Command | Use for | Typical outputs |
|---|---|---|
| `/analyze-change` | Change requests, impact analysis, pre-development analysis | `analysis-index.md`, plus per-program files for directly impacted programs and other files only when needed |
| `/document-program` | Technical documentation of one program or job | `programs/<PROGRAM-ID>.md` or `jobs/<JOB>.md`, registered in `analysis-index.md` |
| `/revalidate-analysis` | Re-checking an existing analysis after sources, documents, or requirements change | Files updated in place, a revalidation summary, and a version-history entry |
| `/project-analysis` | Full analysis of a project from `documents/` and the raw source, kept up to date over the project life; run it with no text to update the set | The project set in `analysis/` (section 7) |
| `/log-anomaly` | Recording a test anomaly, or a status update such as `ANO-001 retest passed` | `07_anomalies.md` (created on first use), with linked tasks and questions |

You can also chat with `cobol-analyst` directly. Simple questions get a chat answer and no files.

## 7. Outputs

The agent picks the output folder in this order: a path you give in the request; an existing analysis for the same subject (found by its `analysis-index.md`); otherwise `analysis/<slug>/` at the root of your analysis folder, where `<slug>` comes from the change id, program, or job name. The full order is defined in `analysis-output.instructions.md`. It never writes into `.github/` folders, never overwrites an earlier analysis in another format (it creates a new set that links to it), and it does not edit sources or documents during analysis.

| File | Appears when |
|---|---|
| `analysis-index.md` | Anything is written. Holds scope, mode (full or partial), confidence, findings, sources, traceability, `Required next:`, and version history |
| `impact.md`, `traceability.md` | The section would be too long for the index |
| `programs/<PROGRAM-ID>.md`, `jobs/<JOB>.md` | A program or job is analyzed in depth |
| `implementation.md`, `tasks.md` | You ask for implementation implications or a task breakdown |
| `diagrams.md` | A diagram is supported by evidence |

There are no empty or "N/A" files.

**Project set (`/project-analysis`).** Written flat into `analysis/` at the root of the folder that holds `documents/` (if `analysis/` already holds another project's set, the agent asks or uses `analysis/<project-slug>/`; a path you give wins). The rules are in `project-output.instructions.md`.

| File | Content |
|---|---|
| `analysis-index.md` | `Set type: project`, file registry, anomaly count, Blocking `Required next` items, version history |
| `01_overview.md` | Description, objective, scope, components, phase, mode, overall confidence |
| `02_analysis.md` | Requirements, current behavior, impact, findings, document/code conflicts, sources, traceability |
| `programs/<MEMBER>.md`, `jobs/<JOB>.md` | Directly impacted artifacts, with a `Required modifications` table |
| `03_implementation_plan.md` | Order of work, changes per artifact, code proposals marked `Proposal - Not validated in the current environment.` |
| `04_tasks.md` | `TSK-nn` tasks with category, dependencies, and status |
| `05_progress.md` | Phase and per-artifact status; Compiled, Tested, and later states only when you report them |
| `06_open_questions.md` | All open questions `Q-nn`; write your answers in each question's `Answer:` field and run `/project-analysis` again |
| `07_anomalies.md` | Test anomalies `ANO-nnn`, created by `/log-anomaly`; status New, Analyzing, Fix proposed, Awaiting retest, Closed, or Rejected |

IDs are never renumbered or deleted; items are marked Answered, Obsolete, or Done (anomalies Closed or Rejected) instead. Proposals never change your source files. How to read and act on each file: [guide/05-reading-the-outputs.md](guide/05-reading-the-outputs.md).

## 8. Labels quick reference

| Label | Meaning |
|---|---|
| Confirmed | Directly evidenced in the code, JCL/PROC, copybook, or DDL/resource definition the agent read. A statement supported only by your request, documentation, comments, or an earlier analysis is Inference at most (exception: provenance details only you can see, such as dataset, member, and retrieval date, stay Confirmed when you state them); where it conflicts with code, code wins and the conflict becomes an open question |
| Inference | Reasoned from evidence, not directly shown; usually carries a 0-100 score |
| Unknown | Cannot be established from the workspace. `Unknown (not analyzed)` means outside the current scope; `Unknown (assumed: ...)` names a working assumption |

Confidence bands: 0-20 very low, 21-40 low, 41-60 medium, 61-80 high, 81-100 very high. Impact classes: direct, indirect, potential, each with a reason.

Fixed phrases: `To be confirmed` accompanies an Unknown value that needs confirmation (it is not a label of its own). `Not validated in the current environment.` marks a check that was not run. `Original not checked - To be confirmed` marks a conclusion drawn from a converted Markdown copy of source when no raw file was available. Implemented, Reviewed, Compiled, Tested, and Production validated mean different things; the agent never claims Compiled or Tested.

## 9. Adjusting `applyTo`

The domain checklists in `simple-agents/.github/instructions/` carry `applyTo` patterns. They are a bonus: the agent reads the right checklist from the content it sees (`PROGRAM-ID`, `EXEC SQL`, `EXEC CICS`, and so on), so analysis works even if no pattern matches. The patterns cover raw source extensions (such as `**/*.cbl`), folders named after a data set qualifier for extensionless members (such as `**/*.cobol/*`), and converted Markdown names kept for older workspaces (such as `**/*.cbl.md`).

Once you know your own file names and folders (for example the extension you chose in **Download All Members...**), edit the `applyTo` line of each checklist to match them:

- Keep values in single quotes, comma-separated, for example `applyTo: '**/*.cbl,**/*.cbl.md'`.
- Matching is case-insensitive. A pattern without a leading `**/` gets one added.
- Never use `**`, `**/*`, `*`, or `**/*.md`. These attach the checklist to every request and waste context. Exception: a short project-context file in your analysis folder may use `applyTo: '**'` ([guide/06-customization.md](guide/06-customization.md#project-context-file)).

## 10. Troubleshooting

More cases and how to report issues: [guide/07-troubleshooting.md](guide/07-troubleshooting.md).

| Symptom | Check |
|---|---|
| `cobol-analyst` or the prompts are missing | `agents-prompts/simple-agents` (or `agents-prompts/copilot-skills-lab` for the lab, or the analysis folder holding the copied `.github/`) must be a workspace-folder root; the repo root itself does not work. Only one of `simple-agents/` and `copilot-skills-lab/` per window. The workspace must be trusted. Reload the window |
| Answers ignore the rules; References does not list `copilot-instructions.md` | Check that the setting `github.copilot.chat.codeGeneration.useInstructionFiles` is enabled (default). In a multi-root workspace, attach `copilot-instructions.md` manually (**Add Context**) or use the copy fallback (section 3) |
| A domain checklist is not used | Ask the agent to read it, for example "read the DB2 checklist". Then adjust `applyTo` (section 9) |
| A tool is disabled or missing in the tool picker | Your organization may restrict it. Enable it in **Configure Tools** if allowed; otherwise report it to your administrator |
| `edit` is blocked | The agent cannot write files. Ask it to return the outputs in chat and save them yourself in the analysis folder |
| Prompt runs with the wrong agent | Select `cobol-analyst` manually and run the prompt again. Check that no other agent has the same name |

## 11. Files in this repository

| Path | Purpose |
|---|---|
| [simple-agents/.github/copilot-instructions.md](simple-agents/.github/copilot-instructions.md) | Global evidence, no-fabrication, missing-artifact, wording, security, and style rules; attached to every chat request |
| [simple-agents/.github/agents/cobol-analyst.agent.md](simple-agents/.github/agents/cobol-analyst.agent.md) | The `cobol-analyst` agent: workflow, impact classification, checklist routing, response modes, change control |
| [simple-agents/.github/prompts/analyze-change.prompt.md](simple-agents/.github/prompts/analyze-change.prompt.md) | `/analyze-change` |
| [simple-agents/.github/prompts/document-program.prompt.md](simple-agents/.github/prompts/document-program.prompt.md) | `/document-program` |
| [simple-agents/.github/prompts/revalidate-analysis.prompt.md](simple-agents/.github/prompts/revalidate-analysis.prompt.md) | `/revalidate-analysis` |
| [simple-agents/.github/prompts/project-analysis.prompt.md](simple-agents/.github/prompts/project-analysis.prompt.md) | `/project-analysis` |
| [simple-agents/.github/prompts/log-anomaly.prompt.md](simple-agents/.github/prompts/log-anomaly.prompt.md) | `/log-anomaly` |
| [simple-agents/.github/instructions/traceability.instructions.md](simple-agents/.github/instructions/traceability.instructions.md) | Provenance, citation formats, traceability chain, full `Required next:` and finding formats |
| [simple-agents/.github/instructions/analysis-output.instructions.md](simple-agents/.github/instructions/analysis-output.instructions.md) | Output location, file selection, templates, version history |
| [simple-agents/.github/instructions/project-output.instructions.md](simple-agents/.github/instructions/project-output.instructions.md) | Project set (`01`-`07` files) and its templates |
| `simple-agents/.github/instructions/{cobol,jcl,db2,vsam,cics,mq}.instructions.md` | Domain review checklists |
| [.gitattributes](.gitattributes) | Normalizes text files to LF line endings and marks common binary types as binary (D-009) |
| [guide/](guide/README.md) | User and maintainer guides (01-08); not loaded by Copilot |
| `README.md` | This short reference; not loaded by Copilot |
