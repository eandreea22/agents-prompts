---
name: analyze-change
description: Analyze a change request or project scope against the mainframe source artifacts in this workspace, classify impact, and write evidence-based analysis outputs scaled to the task.
argument-hint: Change description, change id, or entry program/job
agent: cobol-analyst
tools: ['read', 'search', 'edit', 'todo']
---

Analyze the change, impact, or pre-development request below. Follow the `cobol-analyst` agent: its Inputs, Workflow, Domain checklists, and Writing outputs sections apply here and are not repeated. Global evidence, label, and wording rules come from `copilot-instructions.md`.

## Input

- The request is the text typed after `/analyze-change`. It may be a change description, a change id, an entry program or job, or a file path.
- If the text is empty, ask one question: what change, program, or job to analyze. Do not start until it is answered.

## Steps

1. **Interpret the request.** Restate the business or technical objective in one or two sentences. Note any change id, named artifacts, and constraints. Record what is ambiguous, inconsistent, or risky instead of resolving it silently.
2. **Discover documents.** Look in a `documents/` folder first if one exists, then search the workspace for requirements, specifications, and other documentation about the subject (by change id, program, job, and key terms). Read Markdown and plain text; list other formats as `Unknown (not analyzed)` with a request to convert them.
3. **Identify entry artifacts.** Locate the programs, jobs, copybooks, or definitions named in the request or the documents. Search by name in file names and file content. Read the raw source (including extensionless members and Zowe Explorer workspace folders); a converted Markdown copy is secondary. Skip `.github/`.
4. **Check for earlier analysis.** Search for `analysis-index.md` files and other analysis documents about the subject. Treat every earlier analysis as a hypothesis (agent, Existing analysis is a hypothesis): update a matching `analysis-index.md` set; never overwrite an analysis in another format, link it from a new set instead. If several sets match, list them and ask which one to use. For a full re-check of an older set, recommend `/revalidate-analysis`.
5. **Discover direct dependencies.** From the entry artifacts, find calls, copybooks, JCL steps and PROCs, datasets, DB2 objects, VSAM files, CICS and MQ interfaces. Check which exist locally. Expand one level at a time, only as the evidence requires.
6. **Classify impact.** Assign each relevant artifact to direct, indirect, or potential impact, with a one-line reason and a label. Do this before detailed analysis, and analyze only what the classification makes relevant.
7. **Inspect relevant artifacts.** Read the directly impacted artifacts first, then indirect ones as needed. Before reviewing an artifact, read every checklist whose marker appears in it (agent, Domain checklists).
8. **Record evidence and conflicts.** Cite sources using the reference blocks in [traceability](../instructions/traceability.instructions.md). Record each documentation/code conflict with both sides. Use the finding format for significant findings.
9. **Build the traceability chain.** Link requirement, documents, programs, copybooks, data, interfaces, JCL/PROC, and tasks only where evidence exists. Each link carries its own label. List gaps.
10. **Choose the analysis mode.** Use full mode only when the documentation and the relevant source are sufficiently available; otherwise use partial mode and state why.
11. **Derive implementation implications only if asked** and only once current behavior is understood. Include validation, regression, recovery/rollback, and operational considerations when relevant. State what was not validated.
12. **Collect missing items** (artifacts, documents, decisions) for `Required next:`, split into Blocking and Non-blocking.

Use the `todo` tool to track steps when the analysis spans several artifacts.

## Outputs

Read [analysis-output](../instructions/analysis-output.instructions.md) and [traceability](../instructions/traceability.instructions.md) before writing. Choose the output root by the order in analysis-output. If the matching `analysis-index.md` says `Set type: project`, follow [project-output](../instructions/project-output.instructions.md) instead: no `implementation.md` or `tasks.md`; update `03_implementation_plan.md` and `04_tasks.md`. Otherwise write only what the task needs:

- `analysis-index.md` in the output root: always, when anything is written. It holds request and scope, mode and status, summary, impact classification, findings, conflicts, sources (provenance table), traceability, `Required next:`, review areas, and the version-history entry.
- `programs/<MEMBER>.md`: for each directly impacted program analyzed in depth (per-program template). `jobs/<JOB>.md` for each job analyzed step by step.
- `impact.md`, `traceability.md`: only when the section would be too long for the index (thresholds in analysis-output).
- `implementation.md`, `tasks.md`: only when the user asks for implementation implications or a task breakdown.
- `diagrams.md`: only when a Mermaid diagram is supported by evidence; mark partial diagrams as partial.

Do not create empty files or placeholder files. A simple question answered in chat writes nothing. Edit only inside the output root.

## Final answer

Start with the output root path (or "No files written"). Then, in this order:

1. **Analyzed:** objective and scope, in two to four lines.
2. **Mode:** full or partial, with the reason.
3. **Files written:** created or updated files in the output root.
4. **Impact:** counts in one line — for example `3 direct, 5 indirect, 2 potential (details in analysis-index.md)`, or `impact.md` when that file was created.
5. **Conflicts:** count or "None found in the reviewed artifacts" (details in `analysis-index.md`, Conflicts).
6. **Overall confidence:** label and 0-100 score, with a one-line justification.
7. **`Required next:`** in the full format from [traceability](../instructions/traceability.instructions.md), Blocking first. Omit it only when nothing is missing.

Reviewed artifacts (`analysis-index.md`, Sources), full per-artifact impact entries (Impact classification, or `impact.md`), and areas for future review (Review areas) live in the files; do not restate them in chat.
