# Target architecture

> **Archived 2026-12-09.** Pre-restructure project tracking from the local development workspace, superseded by the current repository documentation.
> Paths named below, such as `simple-agents/...`, `copilot-skills-lab/...` and `agents-prompts/`-relative paths, no longer exist, and links outside this folder no longer resolve. The body is kept unchanged as a record.

Target design for the Copilot-facing deliverables in `agents-prompts/` (T-009). The decision record is [D-013](DECISIONS.md#d-013-target-architecture-for-the-copilot-deliverables) (Accepted 2026-10-05, approved by user; M-3). This page is the shared contract for the Wave-3 implementers (T-012, T-013, T-014, T-015/T-016, T-021). If an implementer needs to deviate from it, they record the change here first.

- **Date:** 2026-10-05. Bookkeeping update the same day after implementation and the simulated dry run (T-020): sections 3, 3.3, 4.4, 4.5, 5, 8, and 9 now reflect the files as built. Update 2026-10-06 (D-015..D-018): raw source, project mode, and anomalies in sections 1 (C-8), 3, 3.1, 3.3, 4.4, 5, and 9 (R-10, R-11).
- **Inputs:** [project_description.md](../project_description.md) (authoritative, D-004), [ANALYSIS.md](ANALYSIS.md) (findings F-001..F-019, [preserve list](ANALYSIS.md#preserve-list) items 1-22), [DECISIONS.md](DECISIONS.md) (D-001..D-012), [COPILOT_FORMATS.md](COPILOT_FORMATS.md), [TRACEABILITY.md](TRACEABILITY.md), and the legacy files `agents-prompts/agent cobol` and `agents-prompts/prompt project analysis`.
- **Labels:** Confirmed, Inference, Unknown (D-005). Format claims rely on COPILOT_FORMATS.md, which was verified for VS Code 1.108.2 / Copilot Chat 0.36.2.

## 1. Constraints applied

| # | Constraint | Source |
|---|---|---|
| C-1 | Use only mechanisms and frontmatter fields that are GA in VS Code 1.108.2 / Copilot Chat 0.36.2: `copilot-instructions.md`, `*.instructions.md`, `*.agent.md`, `*.prompt.md`. Do not use Agent Skills, nested `AGENTS.md`, `user-invocable`, `disable-model-invocation`, `agents`, `hooks`, model arrays, `mode`, or `chat.agentFilesLocations` | D-011, F-017, F-019 |
| C-2 | Tools are `['read', 'search', 'edit', 'todo']` in the agent and in every prompt. Nothing else | D-012, F-016 |
| C-3 | `model:` is not set anywhere. The developer picks the model in the picker (the exact Claude Sonnet 5 id is Unknown) | [COPILOT_FORMATS.md](COPILOT_FORMATS.md#unknown-items) |
| C-4 | `applyTo` matches only files attached to the chat, and instructions are "typically not applied for read operations". Converted Markdown file naming is Unknown. Automatic attachment is therefore never the only path to a rule | F-015, D-006 |
| C-5 | Deliverables live in `agents-prompts/` and must be self-contained there. They cannot link to `COBOL_MD_TESTS/docs/` because that folder is not present in the corporate workspace | D-007 |
| C-6 | `.github/` is discovered only at the root of an open workspace folder | F-018 |
| C-7 | No persona text. Define responsibilities, constraints, workflow, and evidence requirements instead | D-008, F-005 |
| C-8 | No fixed input folders (`documents/`, `programs/`) and no mandatory output file set. Exception since 2026-10-06: project mode (`/project-analysis`) looks for `documents/` first, with a fallback, and writes a fixed project set | F-007, F-008, D-016 |
| C-9 | Agent mode is available and any custom agent is allowed (user, 2026-10-05). Policy limits on individual tools are not reported (Unknown). The design does not wait for them; setup includes a check that the four tools appear in the tool picker | [PLAN.md](PLAN.md#corporate-environment) |
| C-10 | LF line endings, English, relative links, line 1 of every file with frontmatter is exactly `---` | D-009, F-002, F-011 |

## 2. Design principles

1. **Critical rules are always loaded.** Evidence labels, no-fabrication, the missing-artifact rule, and fixed wording live in `copilot-instructions.md`, which is attached to every chat request in every agent (Confirmed, [COPILOT_FORMATS.md](COPILOT_FORMATS.md#githubcopilot-instructionsmd)). Nothing safety-relevant depends on `applyTo`.
2. **Specialized rules load on demand, through three paths.** Each scoped instruction file can be loaded in three ways:
   - **Explicit (primary):** the agent body routes by content markers (for example `EXEC SQL` leads to the DB2 file) and tells the model to read the matching file with `readFile`, using a relative Markdown link. This does not depend on file naming.
   - **Listing (secondary):** because the `read` tool is enabled, VS Code lists every instructions file with its `description`, and the model may read the relevant ones (Confirmed [S11]).
   - **`applyTo` (opportunistic):** broad, documented glob patterns attach the file automatically when a matching file is in context. This is a bonus, never relied on.
3. **Content-based routing, not name-based.** Because converter naming is Unknown (D-006), the agent decides which checklist applies from what it reads (`PROGRAM-ID`, `//... JOB`, `EXEC SQL`, `EXEC CICS`, `MQPUT`, `ORGANIZATION IS INDEXED`), not from file extensions.
4. **One canonical home per rule.** Each preserve-list item has one owning file (section 6). Other files may link to the owner but do not restate it. The single deliberate overlap is a minimal skeleton of the "Required next:" and finding formats in `copilot-instructions.md`. It keeps the core behavior working if the full templates are not loaded.
5. **Thin prompts, workflow in the agent.** The agent carries the analysis workflow so that it also applies in free chat. Prompts add only task-specific scope, steps, and output selection.
6. **Outputs scale to the task.** There is one anchor file (`analysis-index.md`) whenever anything is written, and other files only when they carry evidence-backed content.

## 3. File map

All paths are relative to `agents-prompts/`. Line budgets are upper limits, excluding frontmatter. "Owns" lists preserve-list items whose canonical home is the file; "uses" lists items the file applies or links to.

| Path | Mechanism | Purpose | Budget | Owns | Uses | Package |
|---|---|---|---|---|---|---|
| `.github/copilot-instructions.md` | Repository-wide instructions, always attached | Global evidence, no-fabrication, missing-artifact, wording, security, and style rules | 110 lines / ~1,400 words | 1, 2, 3, 9, 10, 11, 14, 15, 18, 19, 21 | 8, 17 (skeletons) | T-012 |
| `.github/instructions/traceability.instructions.md` | Scoped instructions, no `applyTo`; linked from `copilot-instructions.md`, the agent, and prompts | Runtime copy of the provenance and traceability standard: provenance record, citation rules, reference blocks, traceability chain, full "Required next:" format, finding format | 140 lines (raised from 130 on 2026-10-06: fix-round rules added, mirrored in TRACEABILITY.md) | 7, 8, 17 | 21 | T-012 |
| `.github/instructions/analysis-output.instructions.md` | Scoped instructions, opportunistic `applyTo`; linked from the agent and prompts | Output location discovery, file menu, `analysis-index.md` template, per-program template, version history | 115 lines (raised from 110 on 2026-10-06: project-mode pointer and exceptions) | 16, 22 | 7, 8, 20, 21 | T-015 |
| `.github/instructions/cobol.instructions.md` | Scoped instructions | COBOL and copybook review checklist | 45 lines | 13 (COBOL part) | 1, 3 | T-013 |
| `.github/instructions/jcl.instructions.md` | Scoped instructions | JCL, PROC, and restart/recovery checklist | 40 lines | 13 (JCL part) | 1, 3 | T-013 |
| `.github/instructions/db2.instructions.md` | Scoped instructions | Embedded SQL and DB2 checklist | 35 lines | 13 (DB2 part) | 1, 3 | T-013 |
| `.github/instructions/vsam.instructions.md` | Scoped instructions | VSAM and file-access checklist | 25 lines | 13 (VSAM part) | 1, 3 | T-013 |
| `.github/instructions/cics.instructions.md` | Scoped instructions | CICS checklist | 30 lines | 13 (CICS part) | 1, 3 | T-013 |
| `.github/instructions/mq.instructions.md` | Scoped instructions | MQ checklist | 25 lines | 13 (MQ part) | 1, 3 | T-013 |
| `.github/agents/cobol-analyst.agent.md` | Custom agent | Responsibilities, input discovery, progressive workflow, impact classification, existing-analysis review, full/partial mode, checklist routing, response modes, change control | 170 lines | 4, 5, 6, 12, 20 | all global items via `copilot-instructions.md`; 13 via links | T-014 |
| `.github/prompts/analyze-change.prompt.md` | Prompt file (`/analyze-change`) | Change, impact, or pre-development analysis. Replaces the legacy `projectAnalysis` prompt | 110 lines | none | 5, 6, 7, 8, 16, 20, 21, 22 | T-015 |
| `.github/prompts/document-program.prompt.md` | Prompt file (`/document-program`) | Technical documentation of one program or job | 70 lines | none | 7, 8, 16, 22 | T-015 |
| `.github/prompts/revalidate-analysis.prompt.md` | Prompt file (`/revalidate-analysis`) | Revalidate an existing analysis set against current sources | 70 lines | none | 6, 8, 16, 21 | T-015 |
| `.github/prompts/project-analysis.prompt.md` | Prompt file (`/project-analysis`) | Full project analysis from `documents/` and raw source into the flat `analysis/` project set; re-runs update in place (D-016) | 110 lines | none | 5, 6, 7, 8, 16, 20, 21, 22 | T-029 |
| `.github/prompts/log-anomaly.prompt.md` | Prompt file (`/log-anomaly`) | Record or update a test anomaly in `07_anomalies.md` (D-017) | 50 lines | none | 1, 7, 8, 16 | T-029 |
| `.github/instructions/project-output.instructions.md` | Scoped instructions, no `applyTo`; linked from `project-analysis`, `log-anomaly`, `analyze-change`, `revalidate-analysis`, and `analysis-output` | Project-mode file set (`analysis-index.md`, `01`-`07`, `programs/`, `jobs/`) and templates, snippet rules, ID stability | 130 lines | none (project-mode extension of 16, 22) | 7, 8, 16, 21, 22 | T-028 |
| `README.md` | Plain Markdown, for humans; not loaded by Copilot | Setup (workspace layout), verification, daily flow (Zowe download of raw source to `programs/`, documents converted into `documents/`, prompts, "Required next:" loop), project set, adjusting `applyTo`, troubleshooting | 150 lines | none | none | T-021, T-030 |
| `guide/README.md`, `guide/01-*.md`..`guide/07-*.md` | Plain Markdown, for humans; outside `.github/`, so not loaded by Copilot | User guides: index, getting started, agent, prompts, project workflow, reading the outputs, customization (project-context file, D-019), troubleshooting. Links only inside `agents-prompts/` | 150 lines each | none | none | T-032 |
| `.gitattributes` | Git | `* text=auto eol=lf`, `*.md` LF, binary types (incl. `*.docx`) | 20 lines | none | none | T-019 (D-009) |
| `agent cobol`, `prompt project analysis` | Legacy, not discovered by Copilot (F-001) | Removed per D-014 (commit c718752); history in git, last at 8b0c320 | removed | none | none | T-025 |

Not used, with reasons:

| Mechanism | Reason |
|---|---|
| `AGENTS.md` | Duplicates `copilot-instructions.md` for Copilot. There is no second agent ecosystem in the corporate runtime |
| Agent Skills (`.github/skills/`) | Experimental and off by default in 1.108.2, and gated by account policy (F-017, D-011). **Future optional enhancement:** once the corporate VS Code is 1.109 or later and policy allows, the three prompt workflows could also be offered as skills. They must stay optional |
| `handoffs` | Valid in 1.108, but each prompt already chains naturally through the "Required next:" loop. Possible later addition |
| `model` | C-3 |
| `agents-prompts/docs/` | Not discovered by Copilot and not listed to the model. The `.github/instructions/` folder gives the description listing for free |

Actual sizes on 2026-10-05 (body lines, excluding frontmatter): `copilot-instructions.md` 102, `traceability` 130, `analysis-output` **116 (over its 110 budget by 6; accepted pending review, a candidate for trimming)**, agent 163, prompts 52 / 36 / 40, checklists COBOL 32, JCL 28, DB2 25, CICS 25, VSAM 21, MQ 22, README 116. All others are within budget. Update 2026-10-06 (D-015..D-018, T-027..T-030): two prompts and `project-output` added, prompts go from 3 to 5; `analysis-output` drops one line and gains at most 6 (pointer and project-mode exceptions); README 136 of 150. Actual sizes of the WP-A..WP-C files are recorded by their tasks.

Actual sizes on 2026-10-06, after fix round 2 (T-031), counted with `wc -l` (body = total minus frontmatter; all within budget):

| File | Total | Body | Budget |
|---|---|---|---|
| `copilot-instructions.md` | 104 | 104 | 110 |
| `traceability.instructions.md` | 135 | 132 | 140 |
| `analysis-output.instructions.md` | 116 | 112 | 115 |
| `project-output.instructions.md` | 130 | 127 | 130 |
| `cobol` / `jcl` / `db2` / `vsam` / `cics` / `mq` checklists | 36 / 32 / 29 / 25 / 29 / 26 | 32 / 28 / 25 / 21 / 25 / 22 | 45 / 40 / 35 / 25 / 30 / 25 |
| `cobol-analyst.agent.md` | 170 | 164 | 170 |
| `analyze-change` / `document-program` / `revalidate-analysis` prompts | 59 / 43 / 48 | 52 / 36 / 41 | 110 / 70 / 70 |
| `project-analysis.prompt.md` | 77 | 70 | 110 |
| `log-anomaly.prompt.md` | 33 | 26 | 50 |
| `README.md` | 136 | 136 | 150 |
| `.gitattributes` | 16 | 16 | 20 |

Update 2026-10-06 (T-032, D-019): `copilot-instructions.md` 104 (Scope rule reworded), agent 170 total / 164 body, README 141 of 150. User guides (`wc -l`, budget 150 each): `guide/README.md` 33, `01` 115, `02` 105, `03` 90, `04` 132, `05` 106, `06` 130, `07` 94.

Total context with the agent selected, at budget: about 110 + 140 + 170 = 420 lines, plus one prompt (≤110) and the checklists actually read (25-45 each). The legacy pair was 1,146 lines.

### 3.1 Exact names (cross-file contract)

| Item | Value |
|---|---|
| Agent `name` | `cobol-analyst` (used verbatim in prompt `agent:`) |
| Prompt `name`s | `analyze-change`, `document-program`, `revalidate-analysis`, `project-analysis`, `log-anomaly` |
| Project set (D-016, D-017) | `analysis/` flat: `analysis-index.md` (`Set type: project`), `01_overview.md`, `02_analysis.md`, `03_implementation_plan.md`, `04_tasks.md`, `05_progress.md`, `06_open_questions.md`, `07_anomalies.md` (first `/log-anomaly` only), `programs/<MEMBER>.md`, `jobs/<JOB>.md`; IDs `REQ-nn` (the change itself is `REQ-01`; source IDs kept in a Source ID column), `Q-nn` (replaces sequential "Required next:" numbering), `TSK-nn`, `ANO-nnn` |
| Output anchor file | `analysis-index.md` |
| Per-program file | `programs/<MEMBER>.md` (member name; PROGRAM-ID recorded inside when it differs; fix 4 of T-031); per-job file `jobs/<JOB>.md` |
| Fallback output root | `analysis/<slug>/` in the analysis workspace folder |
| Fixed phrases (verbatim) | `Required next:`, `Blocking`, `Non-blocking`, `To be confirmed`, `Not validated in the current environment.`, `Original not checked - To be confirmed` |
| Status terms (distinct) | Implemented, Reviewed, Compiled, Tested, Production validated |
| Labels | `Confirmed`, `Inference`, `Unknown`, `Unknown (not analyzed)`, `Unknown (assumed: ...)`; optional score `(0-100)` |
| Confidence bands | 0-20 very low, 21-40 low, 41-60 medium, 61-80 high, 81-100 very high |
| Impact classes | direct, indirect, potential (each with a reason) |
| Analysis modes | full, partial |

### 3.2 Relative links (from each file's location)

| From | To | Link target |
|---|---|---|
| `.github/copilot-instructions.md` | traceability | `instructions/traceability.instructions.md` |
| `.github/agents/cobol-analyst.agent.md` | any instructions file | `../instructions/<file>.instructions.md` |
| `.github/prompts/*.prompt.md` | analysis-output, traceability | `../instructions/analysis-output.instructions.md`, `../instructions/traceability.instructions.md` |
| `.github/prompts/project-analysis.prompt.md`, `log-anomaly.prompt.md` | project-output | `../instructions/project-output.instructions.md` |
| `.github/prompts/analyze-change.prompt.md`, `revalidate-analysis.prompt.md` | project-output (when the index says `Set type: project`) | `../instructions/project-output.instructions.md` |
| `.github/instructions/*.instructions.md` | sibling (e.g. `analysis-output` to `project-output`) | `<file>.instructions.md` |

Linked files are for the model. No corporate file links outside `agents-prompts/`.

### 3.3 `applyTo` patterns (opportunistic, adjustable)

Values are single-quoted YAML strings, because a leading `*` is a YAML alias. Matching is case-insensitive (Confirmed [S11]). Each list contains the original source extensions, a guessed `<ext>.md` double-extension form, and guessed folder names. All guessed patterns are Unknown until the converter naming is observed. README section "Adjusting `applyTo`" explains how to edit them. Never use `**`, `**/*`, `*`, or `**/*.md`: these would attach the file to every request (F-015).

| File | `applyTo` (actual frontmatter, read 2026-10-06) |
|---|---|
| `cobol.instructions.md` | `'**/*.cbl,**/*.cob,**/*.cobol,**/*.cpy,**/*.copy,**/*.cbl.md,**/*.cob.md,**/*.cobol.md,**/*.cpy.md,**/*.copy.md,**/cobol/**/*.md,**/copybook*/**/*.md,**/*.cobol/*,**/*.copy/*,**/*.copylib/*'` |
| `jcl.instructions.md` | `'**/*.jcl,**/*.proc,**/*.prc,**/*.jcl.md,**/*.proc.md,**/*.prc.md,**/jcl/**/*.md,**/proclib/**/*.md,**/*.jcl/*,**/*.cntl/*,**/*.proclib/*'` |
| `db2.instructions.md` | `'**/*.sql,**/*.ddl,**/*.dclgen,**/*.sql.md,**/*.ddl.md,**/*.dclgen.md,**/db2/**/*.md,**/*.ddl/*,**/*.dclgen/*'` |
| `vsam.instructions.md` | `'**/*.idcams,**/*.idcams.md,**/vsam/**/*.md,**/*.idcams/*'` |
| `cics.instructions.md` | `'**/*.bms,**/*.bms.md,**/cics/**/*.md,**/*.bms/*'` |
| `mq.instructions.md` | `'**/mq/**/*'` |
| `project-output.instructions.md` | none (linked from the prompts and from `analysis-output`; see 3.2) |
| `analysis-output.instructions.md` | `'**/analysis-index.md'` only. The planned `**/analysis/**/*.md` was dropped because it would also match converted sources stored under a folder named `analysis` (F-028). Applies when the index is edited, where instructions are applied (Inference) |
| `traceability.instructions.md` | none (linked from `copilot-instructions.md`; references from that file are followed, Confirmed [S8, S11]) |

Compared with the original plan, the `*.cobol.md`, `*.copy.md`, `*.prc.md`, and `*.dclgen.md` forms were added after the dry run (F-027). Whether any pattern matches the real converter output is still Unknown (R-2, T-023).

Update 2026-10-06 (D-015): sources are raw, so raw extensions come first. WP-A (T-027) adds data-set-qualifier folder patterns for extensionless members (COBOL `**/*.cobol/*`, `**/*.copy/*`, `**/*.copylib/*`; JCL `**/*.jcl/*`, `**/*.cntl/*`, `**/*.proclib/*`; analogous where sensible), changes MQ to `'**/mq/**/*'`, and keeps the converted-name forms as a fallback. The table above was refreshed from the files when T-027 closed (2026-10-06). Data-set folders downloaded by Zowe are uppercase (e.g. `samples/zowe-sim/SYN.CUST.COBOL/CUSTBAT`), while the patterns are lowercase (`**/*.cobol/*`); whether the case-insensitive matching above also covers such folder segments with extensionless members is Unknown - To be confirmed in T-023. Inside a `zowe-ds` virtual folder `applyTo` does not apply (Inference, R-10).

## 4. Runtime interaction

### 4.1 Workspace layout (resolves F-018)

**Primary: multi-root workspace.** The developer clones `agents-prompts` once and opens a multi-root workspace with two folders: the analysis folder (Zowe-retrieved sources and converted Markdown) and `agents-prompts`. VS Code discovers `.github/` per workspace folder (Confirmed [S12]), so the agent, prompts, and instruction files load without copying, and `git pull` updates them. Whether `copilot-instructions.md` from a non-first folder is attached in a multi-root window is Inference; the dry run (T-020) checks it.

**Fallback: copy.** Copy `agents-prompts/.github/` to the root of the analysis folder. This is simpler, but copies drift and must be refreshed by hand.

The workspace must be trusted: several chat settings are `restricted` (Confirmed [S11]), although the default locations need no workspace setting.

### 4.2 User flow

```text
1. Setup (once)       open multi-root workspace (analysis folder + agents-prompts), trust it;
                      check: agents dropdown shows cobol-analyst, "/" lists the 3 prompts,
                      tool picker shows read/search/edit/todo
2. Retrieve           Zowe Explorer: copy only the starting artifact(s) into the analysis folder
3. Convert            run the existing converter; converted Markdown lands in the analysis folder
4. Run                select cobol-analyst and ask, or run /analyze-change | /document-program |
                      /revalidate-analysis <text>   (each prompt selects cobol-analyst via agent:)
5. Agent works        copilot-instructions.md (+ traceability) always attached
                      -> discovers inputs with search (ignores the agents-prompts folder)
                      -> reads entry artifacts; reads checklists by content markers
                      -> classifies impact, records evidence with labels
                      -> discovers output location, writes only the needed files
                      -> answers in chat and ends with "Required next:" (Blocking first)
6. Loop               developer retrieves Blocking items via Zowe, converts, re-runs the same
                      prompt; the agent finds analysis-index.md, updates it, adds a
                      version-history entry
7. Later              /revalidate-analysis when sources or requirements change (SC-8)
```

### 4.3 What loads when

| Context | Always | When the agent is selected | On demand |
|---|---|---|---|
| Ask/Edit/Agent, any chat | `copilot-instructions.md`; `traceability.instructions.md` through the followed link (Inference that this is eager) | — | instruction files listed by description |
| `cobol-analyst` chat | same | agent body | checklists by content marker; `analysis-output` before writing |
| Prompt run | same | agent body (via `agent: cobol-analyst`) | prompt body links `analysis-output` and `traceability` |

### 4.4 Input discovery

- Inputs are found with `search` (`fileSearch`, `textSearch`, `listDirectory`). `codebase` semantic search may be unavailable (Unknown); `textSearch` is the fallback.
- No fixed folders. Start from what the user names (program, job, change id, file path) and search by name in file names and content.
- **Ignore the customization files:** `.github/` folders are never analysis input or output (the two legacy files were also excluded until they were removed per D-014). Everything else in the workspace is searchable. (The original rule excluded the whole folder that contains the agent, which in the copy setup is the analysis folder itself; fixed after the dry run, F-020.)
- Read raw source (D-015, replacing "prefer converted Markdown"): local files with or without extension, and Zowe Explorer workspace folders (`zowe-ds`, enumerated with `listDirectory` and read with `readFile`; search coverage Unknown, D-018). A converted Markdown copy of a source is secondary and read only if no raw file exists. Citation rules are in `traceability.instructions.md` (`src:` by default, `md:` only when Markdown was read).
- Documentation may be any readable format; read Markdown and plain text. Other formats are listed as Unknown (not analyzed) with a request to convert them. This resolves F-003.

### 4.5 Output location convention (discovered, not hardcoded)

Resolution order. It is defined only in `analysis-output.instructions.md`; the agent and prompts link to it and do not restate it (F-025). Summary:

1. A path the user gives in the request.
2. An existing analysis set for the same subject: search `**/analysis-index.md` and match on title or request. If there are several candidates, list them and ask.
3. Fallback: `analysis/<slug>/` at the root of the workspace folder that holds the analyzed sources (never `agents-prompts`). `<slug>` is a lowercase kebab-case form of the change id if given, otherwise the program or job name, otherwise a short topic. The first line of the chat answer states the chosen path.

An earlier analysis in another format (not an `analysis-index.md` set) is never edited: a new set is created at step 3 and links to it (F-021). Edits are limited to that folder. The agent never edits sources, converted Markdown, or `.github/` during analysis. Code changes are covered by change control (item 4, section 4.8).

### 4.6 Output scaling

| File (in the output root) | Create when | Otherwise |
|---|---|---|
| `analysis-index.md` | Anything is written. Sections: Request and scope; Mode and status; Summary; Impact classification; Findings; Sources (provenance table); Traceability; Required next; Version history | Chat-only answers (simple questions) write nothing |
| `impact.md` | The impact section would exceed about 80 lines | Section in the index |
| `traceability.md` | The chain has more than about 10 rows | Section in the index |
| `programs/<PROGRAM-ID>.md` | A program is analyzed in depth (item 22 template) | Row in the index Findings |
| `jobs/<JOB>.md` | A job is analyzed step by step | Row in the index |
| `implementation.md` | The user asks for implementation implications and current behavior is understood | Not created |
| `tasks.md` | The user asks for a task breakdown | Not created |
| `diagrams.md` | A Mermaid diagram is supported by evidence (partial diagrams say so) | Not created |

There are no empty files and no "N/A" files. Open questions are part of "Required next:" (item 8), so no separate open-questions file is needed. The legacy progress tracker is replaced by the index Mode and status section plus the version history (item 16).

### 4.7 Missing artifacts, labels, and confidence

- **Missing artifacts:** never guess. Continue with limited scope, then end every chat answer that has gaps with `Required next:`, and mirror it in `analysis-index.md`. The short form (type, name, reason, needed to determine) is in `copilot-instructions.md`. The full form in `traceability.instructions.md` adds Category, Retrieve (Zowe dataset/member if visible, otherwise `Unknown - To be confirmed`), and Owner, split into Blocking and Non-blocking. The agent has no mainframe access; the developer retrieves.
- **Labels:** every claim, table row, impact classification, and traceability link carries Confirmed, Inference, or Unknown (with `(not analyzed)` or `(assumed: ...)`).
- **Confidence:** an optional 0-100 score next to the label, mostly for Inference. It is required for significant findings (with a one-line justification) and for the overall analysis in the index. Confidence considers the documentation and code reviewed, dependency completeness, documentation/code consistency, and artifact availability (item 21). Partial mode lowers confidence and avoids strong conclusions (item 20).
- **Significant findings** use Finding / Evidence / Impact / Confidence / Recommendation (item 17).

### 4.8 Change control

Analysis and documentation are the default. The agent modifies code only when the user explicitly asks. It then states the intended change first, edits only the local workspace copy, lists the files changed, and states validations not performed. It uses the five status terms distinctly and never claims Compiled or Tested (item 4, item 11). Returning changes to the mainframe is the developer's normal change process; the agent has no tool for it.

## 5. Prompts

| Prompt | Use for | Steps (summary) | Typical outputs |
|---|---|---|---|
| `/analyze-change` | Change requests, impact analysis, pre-development analysis | Interpret the request; discover documents and entry artifacts; check for an existing set (treat it as a hypothesis); classify impact direct/indirect/potential with reasons; inspect only relevant artifacts; record evidence and conflicts; choose full or partial mode; derive implementation implications only if asked and supported | `analysis-index.md`, plus `programs/` files for directly impacted programs, and `impact.md`/`traceability.md`/`implementation.md` only when they meet section 4.6 |
| `/document-program` | Technical documentation of one program (or job) | Locate the converted Markdown; read it; read checklists by marker; map calls, copybooks, files, tables, and interfaces one level deep; fill the item 22 template; unresolved items go to Required next | `programs/<PROGRAM-ID>.md` (or `jobs/<JOB>.md`), registered in `analysis-index.md` |
| `/revalidate-analysis` | Re-checking an existing set after sources, documents, or requirements change | Locate the set; re-read cited sources and compare retrieval dates and version markers; classify each conclusion as still confirmed, partly confirmed (added after the dry run, F-021), changed, unsupported, or obsolete; preserve confirmed content; correct the rest; add a version-history entry | Updated files in place, a version-history entry, and a revalidation summary in the index |
| `/project-analysis` (D-016) | Full analysis of a project, kept current through analysis, development, and testing | Discover `documents/` (fallback search with a Non-blocking note; non-Markdown documents `Unknown (not analyzed)`), raw sources (`programs/`, `zowe-ds` folders, extensionless members, typed by content), earlier analyses; follow the agent workflow and the analyze-change steps; write the set. Re-run: read answers in `06_open_questions.md` first, update in place, never renumber or delete IDs, append one version-history entry | `analysis/` project set per `project-output.instructions.md`: `analysis-index.md`, `01`-`06`, `programs/`/`jobs/` for direct impact; code proposals only for artifacts read in full, status never beyond "Proposed" |
| `/log-anomaly` (D-017) | A test anomaly report, or a status update such as `ANO-001 retest passed` | Append or update `ANO-nnn`; read suspected sources to propose a cause (Inference with score; never edit sources, never invent codes); add linked `TSK-`/`Q-` items; update progress and version history | `07_anomalies.md` (created on first use), `04_tasks.md`, `05_progress.md`, `06_open_questions.md` |

## 6. Preserve-list ownership

| # | Rule (short) | Canonical file | Also applied in |
|---|---|---|---|
| 1 | No invented artifacts or results | copilot-instructions | checklists (domain wording) |
| 2 | State what is missing, impact, continue limited | copilot-instructions | agent, prompts |
| 3 | Found/inferred/to-verify mapped to labels; no unseen line numbers | copilot-instructions | traceability (citation rules) |
| 4 | Analysis before modification; list changed files; validations not done | agent | none |
| 5 | Direct/indirect/potential impact with reasons; not every program | agent | analyze-change |
| 6 | Existing analysis is a hypothesis | agent | analyze-change, revalidate-analysis |
| 7 | Traceability chain with provenance, VSAM/CICS/MQ | traceability | analysis-output, prompts |
| 8 | "Required next:" with blocking split, category, owner | traceability (full); copilot-instructions (skeleton) | agent, prompts |
| 9 | Flag doc/code conflicts | copilot-instructions | none |
| 10 | `To be confirmed`; `Not validated in the current environment.` | copilot-instructions | none |
| 11 | Implemented/Reviewed/Compiled/Tested/Production validated distinct | copilot-instructions | agent (change control) |
| 12 | Response modes sized to the request | agent | none |
| 13 | COBOL/DB2/JCL/VSAM/CICS/MQ checklists | six domain instruction files | agent (routing) |
| 14 | Security and sensitive data | copilot-instructions | none |
| 15 | Token economy and final check | copilot-instructions | none |
| 16 | Version history | analysis-output | prompts |
| 17 | Finding format | traceability (full); copilot-instructions (skeleton) | none |
| 18 | Workspace is not the whole landscape | copilot-instructions | none |
| 19 | Never claim a complete search | copilot-instructions | none |
| 20 | Full vs partial mode | agent | analysis-output (index field), prompts |
| 21 | 0-100 bands and what confidence considers | copilot-instructions | traceability, analysis-output |
| 22 | Per-program evidence and confidence section | analysis-output | document-program, analyze-change |

Legacy content not on the preserve list (persona, core-principles list, production mindset, performance and testing lists) is dropped. Two exceptions are kept in condensed form: one constraint line in the agent ("prioritize correctness, data integrity, production stability, backward compatibility") and the "testing and rollback" element of the design-change response mode.

## 7. Success criteria mapping

| SC | Criterion | Carried by | Residual gap |
|---|---|---|---|
| SC-1 | Retrieve only needed artifacts via Zowe | agent (progressive gathering), traceability §Required next (Retrieve field), README (retrieval step) | Zowe paths are only known when visible (Unknown otherwise) |
| SC-2 | Convert with the existing workflow | README (conversion step), traceability (provenance: Converted Markdown field, `md:`/`src:` citations), agent (content-based routing, no naming dependency) | Cannot be tested on real converter output locally (D-010) |
| SC-3 | Structured evidence-based analysis in Copilot | copilot-instructions, agent, all `.github/` files in discoverable 1.108 formats | Corporate policy on tools Unknown (C-9) |
| SC-4 | Progressive dependency discovery | agent (workflow, impact classes), `search` tool, analyze-change | none |
| SC-5 | Precise missing-context requests | copilot-instructions (skeleton), traceability (full format), all prompts | none |
| SC-6 | Traceable technical documentation | document-program, analysis-output (templates), traceability | none |
| SC-7 | Impact/change analysis without invention | copilot-instructions (items 1, 18, 19), agent (items 4, 5), analyze-change | none |
| SC-8 | Revalidation over time | revalidate-analysis, analysis-output (version history), traceability (retrieval date, version marker) | none |

## 8. Legacy files

`agents-prompts/agent cobol` and `agents-prompts/prompt project analysis` were removed per D-014 on 2026-10-05, approved by the user before the real dry run T-023 (commit c718752, pushed to `origin/main` by the user; T-025, T-026). Their history remains in git, last present at 8b0c320; the legacy line references in this document point to that version. Legacy references were removed from the README, agent, prompts, `analysis-output.instructions.md`, and `.gitattributes`, and the exclusion rules now exclude only `.github/`.

## 9. Open risks

| ID | Risk | Label | Mitigation / check |
|---|---|---|---|
| R-1 | Relative links in the agent body may be resolved eagerly, which would load all six checklists every turn | Unknown | Still Unknown after the simulated dry run: the chat References list could not be observed. T-023 checks it. Fallback: write checklist paths as inline code instead of links |
| R-2 | `applyTo` guesses never match the converter's naming | Inference | Patterns extended after the dry run (F-027). By design they are opportunistic; explicit routing is primary. Adjust after the first real conversion (README section 9, T-023) |
| R-3 | `copilot-instructions.md` of the second folder in a multi-root workspace is not attached | Unknown | Not testable locally. Mitigated: the agent now reads `copilot-instructions.md` itself when it is not attached (F-026), and the README explains manual attachment. T-023 checks. Fallback: copy `.github/` (section 4.1) |
| R-4 | Corporate policy restricts a tool (`edit`, `read`) or locks chat settings | Unknown | Setup check in the README. Without `edit`, outputs are returned in chat for the developer to save |
| R-5 | The runtime copy `traceability.instructions.md` drifts from `docs/TRACEABILITY.md` | Inference | `docs/TRACEABILITY.md` is the design master; its intro now names the runtime copy and requires same-session sync. The dry-run fixes (F-022, F-023) were applied to both |
| R-6 | `copilot-instructions.md` applies to all chats in the window, including unrelated work in the analysis folder | Confirmed | Its rules are general (evidence and wording), so the side effects are acceptable |
| R-7 | Prompt `agent: cobol-analyst` does not resolve (for example a name collision with a user-profile agent) | Unknown | Not testable locally. Prompts repeat the same `tools` list, so tools still apply. The agent `name` is unique and lowercase. T-023 checks |
| R-8 | The model skips reading a checklist | Inference | In the simulated run the checklists were read by marker, but that is not Copilot behavior. The routing table is short and imperative, and the listing mechanism is a second path. T-023 checks |
| R-9 | No local Copilot 1.108.2 runtime exists to execute the dry run | Confirmed | Confirmed 2026-10-05: T-020 was simulated, so its results are Inference. The real run is T-023 on the corporate machine with the synthetic samples (D-010) |
| R-10 | In a Zowe Explorer workspace folder (`zowe-ds`, Add to Workspace), `textSearch`/`fileSearch` return nothing or partial results, and `.github/` discovery and `applyTo` do not work inside it (known issue zowe-explorer-vscode#4520) | Inference | D-018: local download to `programs/` is primary. In a `zowe-ds` folder the prompts enumerate with `listDirectory`, read with `readFile`, list the members read, mark completeness Unknown, and add a `Required next:` item to download locally. T-023 TC-11 records the real coverage |
| R-11 | The flat `analysis/` project set collides with another project's set or with per-subject sets `analysis/<slug>/` in the same folder | Inference | `project-output.instructions.md`: if `analysis/analysis-index.md` belongs to a different project, ask the user or use `analysis/<project-slug>/`; a user-given path wins. Other prompts follow project-output only when they find `Set type: project` (TC-9) |

## 10. Work packages for implementation

Rules for every package:

- Line 1 is exactly `---`. Use LF, English, and the D-005 labels only.
- No persona, no Claude-specific syntax, and no fields outside the 1.108 tables in [COPILOT_FORMATS.md](COPILOT_FORMATS.md).
- Use only the names in section 3.1 and the links in section 3.2. No link may leave `agents-prompts/`.
- Write imperative, single-statement rules. Each rule appears once (section 6).
- Respect the line budgets.
- Do not edit files owned by another package. Report needed changes back to the control plane.
- No commits (D-007).

### WP-T-012: global instructions and traceability

- **Files:** `agents-prompts/.github/copilot-instructions.md`, `agents-prompts/.github/instructions/traceability.instructions.md`.
- **Frontmatter:** `copilot-instructions.md` has none. `traceability.instructions.md`:

  ```yaml
  ---
  description: 'Provenance record, source citation formats, traceability chain, full Required next format, and finding format for COBOL/mainframe analysis. Read before writing analysis outputs or citing evidence.'
  ---
  ```

- **`copilot-instructions.md` sections** (in this order):
  1. Scope: one or two lines. The workspace holds mainframe artifacts retrieved through Zowe and converted to Markdown. The original source is authoritative and the Markdown is a representation. Answer in English even if code or comments are not.
  2. Evidence labels: the three labels with definitions, `(not analyzed)` and `(assumed: ...)`, the optional 0-100 score, the bands, and what confidence considers (items 3, 21).
  3. No fabrication: item 1 list (programs, copybooks, JCL/PROC, datasets, DB2, VSAM, CICS, MQ, codes, results, line numbers, paragraphs), plus items 18 and 19.
  4. Missing information: item 2, and the short "Required next:" skeleton (type, name, reason, needed to determine; Blocking/Non-blocking), linking to the full format.
  5. Conflicts: item 9.
  6. Fixed wording and status terms: items 10 and 11.
  7. Significant findings: the five-field skeleton (item 17), linking to the full format.
  8. Security: item 14, condensed to about 6 bullets.
  9. Style and final check: item 15, condensed to about 8 bullets; the check uses "Confirmed vs Inference/Unknown".
  10. Standards: link to `instructions/traceability.instructions.md`.
- **`traceability.instructions.md`:** a condensed runtime copy of [TRACEABILITY.md](TRACEABILITY.md) sections 1-7 (ground rules, provenance record table, Markdown vs original citation, reference blocks for COBOL/JCL/copybook/DB2/VSAM/CICS/MQ, traceability chain with template table, full "Required next:" with Category/Retrieve/Owner, finding format). Keep one short synthetic example (the `ZZ` names) only where it disambiguates a format. Drop the filled multi-row examples. No links to `docs/`.
- **Budgets:** 110 lines (~1,400 words) and 130 lines.
- **Acceptance:** owns items 1, 2, 3, 9, 10, 11, 14, 15, 18, 19, 21 (global) and 7, 8, 17 (traceability). The fixed phrases match section 3.1 verbatim.

### WP-T-013: domain checklists

- **Files:** `agents-prompts/.github/instructions/{cobol,jcl,db2,vsam,cics,mq}.instructions.md`.
- **Frontmatter** (example for COBOL; the others follow the section 3.3 patterns):

  ```yaml
  ---
  description: 'COBOL program and copybook review checklist (data definitions, control flow, file status, return codes, abend risks). Read when analyzing COBOL source or copybooks, including converted Markdown.'
  applyTo: '**/*.cbl,**/*.cob,**/*.cobol,**/*.cpy,**/*.copy,**/*.cbl.md,**/*.cob.md,**/*.cpy.md,**/cobol/**/*.md,**/copybook*/**/*.md'
  ---
  ```

- **Body for each file:**
  - `## Check when present`: a condensed bullet list of the legacy items for that domain (`agent cobol` lines: COBOL 287-347, DB2 349-388, JCL 390-424, VSAM 426-442, CICS 444-470, MQ 472-488). Merge near-duplicates and drop performance items that need measurements unless they are framed as "state required validation".
  - `## Do not claim without evidence`: the legacy "do not" rules for that domain (for example, no abend risk confirmed without execution path and data, no index use without EXPLAIN, no restartability from a restart parameter alone, no VSAM layout assumed, no CICS success without response handling, no MQ delivery guarantee).
  - `## Cite as`: one line naming the matching reference block in `traceability.instructions.md` (sibling link).
- **Rules:** no global rules repeated; no persona; labels only from D-005.
- **Budgets:** COBOL 45, JCL 40, DB2 35, CICS 30, VSAM 25, MQ 25 lines.
- **Acceptance:** item 13 is fully covered across the six files; each `description` says what the file is and when to read it.

### WP-T-014: agent

- **File:** `agents-prompts/.github/agents/cobol-analyst.agent.md`.
- **Frontmatter (exact):**

  ```yaml
  ---
  name: cobol-analyst
  description: Evidence-first analysis and documentation of COBOL, copybook, JCL, DB2, VSAM, CICS, and MQ artifacts converted to Markdown in this workspace. Requests missing artifacts instead of guessing.
  argument-hint: Describe the change, program, job, or question to analyze
  tools: ['read', 'search', 'edit', 'todo']
  ---
  ```

  Do not add `model`, `target`, `infer`, `handoffs`, or any 1.109+ field.
- **Body sections** (in this order):
  1. `## Responsibilities and limits`: an analysis and documentation assistant; no mainframe access; does not replace human review, testing, or approval; the one-line priority constraint (section 6). No persona (D-008).
  2. `## Inputs`: section 4.4 rules, including ignoring the customization folder, preferring converted Markdown, and handling documentation formats.
  3. `## Workflow`: progressive context gathering (start from the named artifact, find direct dependencies, check which exist locally, read only what is relevant, record unresolved items, request through "Required next:", expand as evidence requires). Then the analysis method, items 5, 6, and 20, and challenging inconsistent, incomplete, risky, or ambiguous requirements.
  4. `## Domain checklists`: a routing table with marker and file, for example `PROGRAM-ID`/`COPY` → `[cobol](../instructions/cobol.instructions.md)`; `//name JOB`/`EXEC PGM=`/`PROC` → jcl; `EXEC SQL` → db2; `ORGANIZATION IS INDEXED`/`DEFINE CLUSTER` → vsam; `EXEC CICS` → cics; `MQOPEN`/`MQPUT`/`MQGET` → mq. Add the instruction: "Before reviewing an artifact, read every checklist whose marker appears in it."
  5. `## Response modes`: item 12. Simple question, code review, design change / impact analysis, production issue, documentation. Each mode has a short numbered element list condensed from legacy lines 215-285.
  6. `## Writing outputs`: read `[analysis-output](../instructions/analysis-output.instructions.md)` and `[traceability](../instructions/traceability.instructions.md)` before writing. Edits are limited to the output root (section 4.5).
  7. `## Change control`: item 4, as in section 4.8.
- **Budget:** 170 lines.
- **Acceptance:** owns items 4, 5, 6, 12, 20; no global rule restated; all six checklists linked.

### WP-T-015/T-016: prompts, output standard, and label sweep

- **Files:** `agents-prompts/.github/prompts/{analyze-change,document-program,revalidate-analysis}.prompt.md`, `agents-prompts/.github/instructions/analysis-output.instructions.md`.
- **Prompt frontmatter** (pattern; `name`, `description`, and `argument-hint` differ per prompt):

  ```yaml
  ---
  name: analyze-change
  description: Analyze a change request or project scope against the converted mainframe artifacts in this workspace, classify impact, and write evidence-based analysis outputs scaled to the task.
  argument-hint: Change description, change id, or entry program/job
  agent: cobol-analyst
  tools: ['read', 'search', 'edit', 'todo']
  ---
  ```

  - `document-program`: argument-hint `Program or job name`.
  - `revalidate-analysis`: argument-hint `Path to analysis-index.md, or the subject to revalidate`.
  - Do not use `mode` or `model`.
- **Prompt body:** `## Input` (the text after the command; if it is empty, ask one question); `## Steps` (section 5); `## Outputs` (which files from section 4.6 apply, with a link to `analysis-output`); `## Final answer` (analyze-change: what was analyzed, reviewed artifacts, files written, direct/indirect/potential lists, overall confidence with justification, areas for future review, then `Required next:`; the other prompts use an adapted subset). Workflow rules owned by the agent are referenced, not restated. Budgets: 110, 70, and 70 lines.
- **`analysis-output.instructions.md`:**

  ```yaml
  ---
  description: 'Where analysis outputs go and how they are structured: output location discovery, file selection, analysis-index.md and per-program templates, version history. Read before creating or updating analysis files.'
  applyTo: '**/analysis-index.md,**/analysis/**/*.md'
  ---
  ```

  Sections:
  - `## Output location` (section 4.5).
  - `## Which files to create` (the section 4.6 table).
  - `## analysis-index.md template` (the headings listed in section 4.6; the Mode and status field holds full/partial, overall confidence, and last updated).
  - `## Per-program template` (item 22: program, purpose, role, inputs, outputs, called programs, calling programs if inferable, copybooks, files/tables/interfaces, main flow, key paragraphs, observations and risks, missing dependencies, evidence, confidence with label, score, rationale, and unresolved uncertainties, review areas). Note that the per-job template uses the same headings adapted to steps and DDs.
  - `## Version history` (item 16: date, reason, files, summary; append-only).

  Budget: 110 lines.
- **T-016 label sweep (after all packages finish):** grep `agents-prompts/.github/` for `Likely`, `Assumption`, `Not analyzed` (outside `Unknown (not analyzed)`), `Open Question`, `[Confirmed]`, and percentage-only confidence. Fix them in place following D-005, and report findings for files owned by other packages.
- **Acceptance:** the stray-backtick issue does not recur (F-002); no fixed folders (F-007); no mandatory file set (F-008); `read` is present (F-016); items 16 and 22 are owned.

### WP-T-021: user guide

- **File:** `agents-prompts/README.md`. It is for humans and has no frontmatter.
- **Sections:**
  1. What this is: three sentences.
  2. Prerequisites: VS Code 1.108.2+, Copilot Chat 0.36.2+, Zowe Explorer, the converter.
  3. Setup: the multi-root workspace (primary) and copying `.github/` (fallback), plus workspace trust.
  4. Verify setup: the agent appears in the dropdown, `/` lists the three prompts, the tool picker shows read/search/edit/todo, and the References list shows `copilot-instructions.md`.
  5. Daily flow: section 4.2 steps 2-7 in prose. Leave `model` to the picker.
  6. Prompts: the section 5 table, condensed.
  7. Outputs: where they go and which files appear.
  8. Labels quick reference.
  9. Adjusting `applyTo`: how to edit the patterns once converter naming is known, and which patterns never to use.
  10. Troubleshooting: the agent is missing, instructions are not applied, a tool is disabled, or `edit` is blocked (outputs then come back in chat).
  11. Files in this repo (the legacy files were removed per D-014).
- **Budget:** 150 lines.
- **Acceptance:** self-contained, with no links outside `agents-prompts/`; describes the Zowe and converter steps without naming real datasets (synthetic placeholders such as `HLQ.SRC.COBOL(MEMBER)`).

### Order and dependencies

T-012, T-013, T-014, T-015, and T-021 can run in parallel against this contract. T-016 runs last (sweep). T-019 adds `.gitattributes` at any time. T-020 (dry run) follows all of them and checks R-1, R-3, R-7, and R-8.
