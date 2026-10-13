---
name: project-analysis
description: Full project analysis from documents/ and raw sources into the analysis/ project set (overview, analysis, per-artifact changes, implementation plan, tasks, progress, open questions).
argument-hint: Project description (or empty to update the existing project set)
agent: cobol-analyst
tools: ['read', 'search', 'edit', 'todo']
---

Analyze a whole project and write or update the project set. Follow the `cobol-analyst` agent: its Inputs, Workflow, Domain checklists, Writing outputs, and Change control sections apply here and are not repeated. Global evidence, label, and wording rules come from `copilot-instructions.md`. The file set, templates, and snippet rules are in [project-output](../instructions/project-output.instructions.md).

## Input

- The project description is the text typed after `/project-analysis`: objective, change id, scope, constraints, or a path for the output root.
- If the text is empty and no project set exists, ask one question: what the project is about. Do not start until it is answered.
- If the text is empty and a project set exists, run an update (see Re-run).

## Discovery

1. **Documents.** Look for a `documents/` folder (any letter case) at the root of a workspace folder, otherwise anywhere in the workspace. Read Markdown and plain text files. List every other format as `Unknown (not analyzed)` and ask for it to be converted.
   - Then search the rest of the workspace for the change id and the key terms of the description, excluding `.github/`, `analysis/`, and Markdown copies of source, to find change requests and specifications outside `documents/`. List every document found and where.
   - If no `documents/` folder exists, add a Non-blocking `Required next:` item: "documents/ not found".
2. **Sources.** Look in this order:
   - a local `programs/` folder;
   - workspace folders added through Zowe Explorer "Add to Workspace" (URI scheme `zowe-ds`; members may have no extension);
   - any other raw files: `.cbl`, `.cob`, `.cpy`, `.jcl`, `.proc`, `.prc`, `.sql`, `.ddl`, `.bms`, or no extension.
   - Decide each type from content with the marker table in the agent (Domain checklists), never from the name.
   - Raw source is primary. Read a converted Markdown copy of a source only when no raw file exists, and cite it as Markdown.
3. **Zowe folders.** If sources exist only in a `zowe-ds` folder:
   - enumerate members with `listDirectory` and read each needed member with `readFile`;
   - state that text and file search coverage of that folder may be incomplete, and set source completeness to `Unknown`;
   - add a Non-blocking `Required next:` item: download the members with Zowe Explorer "Download All Members..." (v3.5.0 or later; untick Generate Directory Structure; set Override File Extension, for example `cbl`, `cpy`, `jcl`) into a local `programs/` folder, or, before v3.5.0, open each member and use File > Save As;
   - make that item Blocking when a member the analysis needs could not be read.
4. **Earlier analysis.** Search `**/analysis-index.md` and other analysis documents about the project. Treat each as a hypothesis (agent, Existing analysis is a hypothesis).

## Steps

1. **Interpret the description** as in `/analyze-change` step 1. Record ambiguous, inconsistent, or risky requirements (agent, Challenge requirements).
2. **Extract requirements** from the description and the documents. The change itself is `REQ-01`; give each further requirement the next `REQ-nn` and cite its source. Keep an ID the source already uses (for example `BR-02`) in a Source ID column.
3. **Run the analysis** with the agent Workflow (Progressive context gathering, Analysis method, Impact classification, Full and partial mode) and `/analyze-change` steps 5-10. Do not restate them; apply them to the whole project scope.
4. **Read every directly impacted artifact in full** before writing its file or a snippet for it. An artifact only seen through a reference or a partial read gets a row in `02_analysis.md`, not a file.
5. **Derive the implementation plan** once current behavior is understood: order of work, per-artifact changes, proposed code snippets (rules in project-output), compile, bind, test, and rollback considerations. Never edit sources. A snippet never goes beyond `Proposed`.
6. **Break the work into tasks** (`TSK-nn`) and link each to its `REQ-nn`, `Q-nn`, or `ANO-nnn`.
7. **Collect every missing item** (artifact, document, decision) as an open question `Q-nn`, Blocking or Non-blocking.

Use the `todo` tool to track the steps and the artifacts.

## Outputs

Read [project-output](../instructions/project-output.instructions.md), [analysis-output](../instructions/analysis-output.instructions.md), and [traceability](../instructions/traceability.instructions.md) before writing.

- **Output root:** by the Project root order in project-output (default `analysis/` at the root of the workspace folder that holds `documents/`, files directly in it).
- **Files:** `analysis-index.md` (`Set type: project`), `01_overview.md` to `06_open_questions.md`, and `programs/<MEMBER>.md` or `jobs/<JOB>.md` for direct-impact artifacts read in full. `diagrams.md` only when evidence supports it. Never create `07_anomalies.md`; `/log-anomaly` creates it.
- Always write `analysis-index.md` and `01` to `06`, with the content, templates, and status rules in project-output. `06_open_questions.md` holds the full `Required next:` register; the index lists only the Blocking items.
- Edit only inside the output root. Never write into `.github/` or into source folders.

## Re-run

The existing project set is a hypothesis. Update it in place:

1. Read `06_open_questions.md` first, and apply the answers the user filled in.
2. Read the other files of the set, then re-check their conclusions against the current documents and sources.
3. Keep every `REQ-`, `Q-`, `TSK-`, and `ANO-` ID (project-output, ID stability): mark items `Answered`, `Obsolete`, or `Done`; add new items with the next free number.
4. Append exactly one Version-history entry (project-output, Version history).
5. Update `05_progress.md` (phase, blockers, next actions, update log).

## Final answer

Start with the output root path. Then, in this order:

1. **Project:** objective and scope, in two to four lines.
2. **Mode:** full or partial, with the reason.
3. **Inputs:** counts in one line — for example `4 documents read, 1 not analyzed; 12 sources read (local), 3 sources read (Zowe)` (full list in `02_analysis.md` Sources).
4. **Files written:** created or updated files.
5. **Impact:** counts in one line — for example `8 direct, 4 indirect, 2 potential (details in 02_analysis.md)`.
6. **Conflicts:** count or "None found in the reviewed artifacts" (details in `02_analysis.md`).
7. **Overall confidence:** label and 0-100 score, with a one-line justification.
8. **`Required next:`** the Blocking items in the full format from [traceability](../instructions/traceability.instructions.md), the count of Non-blocking items, and a link to `06_open_questions.md`, which holds the full register.

Per-document and per-artifact detail lives in `01_overview.md`, `02_analysis.md`, and the per-artifact files; do not restate them in chat.
