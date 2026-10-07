---
name: document-program
description: Write traceable technical documentation for one COBOL program or one JCL job from the mainframe source artifacts in this workspace, using the per-program or per-job template.
argument-hint: Program or job name
agent: cobol-analyst
tools: ['read', 'search', 'edit', 'todo']
---

Document one program or one job. Follow the `cobol-analyst` agent: its Inputs, Workflow, Domain checklists, and Writing outputs sections apply here and are not repeated. Global evidence, label, and wording rules come from `copilot-instructions.md`.

## Input

- The subject is the text typed after `/document-program`: a program id, a job name, or a file path.
- If the text is empty or names more than one program or job, ask one question: which single program or job to document.

## Steps

1. **Locate the artifact.** Search file names and content for the name (for example `PROGRAM-ID. <name>` or `//<name> JOB`). Read the raw source (including extensionless members and Zowe Explorer workspace folders); a converted Markdown copy is secondary. Skip `.github/`. If nothing is found, write no file and answer with `Required next:` for the artifact.
2. **Read it fully**, and read every checklist whose marker appears in it (agent, Domain checklists).
3. **Map dependencies one level deep:** called programs, copybooks, files and datasets, DB2 tables, VSAM files, CICS and MQ interfaces, and for a job its steps, PROCs, programs, and DDs. Check whether each exists locally. Read a dependency only when it is needed to explain this artifact (for example a copybook record layout). Do not document the dependencies themselves.
4. **Look for callers** with a text search for the name. Report only callers found in the workspace, and state that the workspace may not hold every caller.
5. **Look for documentation** (in `documents/` first if it exists) that describes the artifact and compare it with the code. Record each conflict with both sides.
6. **Check for existing documentation** of the same artifact, in an analysis set or any other document. Treat it as a hypothesis (agent, Existing analysis is a hypothesis): update a file of an `analysis-index.md` set in place and keep content that the current source still confirms; never overwrite a document in another format, link it from the index instead.
7. **Fill the template.** Use the per-program template (or the per-job template) from [analysis-output](../instructions/analysis-output.instructions.md). Cite statements with the reference blocks in [traceability](../instructions/traceability.instructions.md) and give each a label.
8. **Collect unresolved items** (missing dependencies, unclear behavior, conflicts) for `Required next:`.

## Outputs

Read [analysis-output](../instructions/analysis-output.instructions.md) before writing, and choose the output root only by its resolution order.

- `programs/<MEMBER>.md` for a program (record the PROGRAM-ID inside the file), or `jobs/<JOB>.md` for a job, in the output root.
- `analysis-index.md` in the output root: create it, or register the new file in it, with the provenance row, `Required next:`, and a version-history entry.
- No other files unless the user asks for them.

## Final answer

Start with the output root path. Then:

1. **Documented:** the program or job, its type, and the file read.
2. **Files written:** created or updated files.
3. **Dependencies:** counts in one line — for example `6 found locally, 2 not available` (details in the file). List each not-available dependency with its label; those feed `Required next:`.
4. **Confidence:** label and 0-100 score, with a one-line justification.
5. **`Required next:`** in the full format from [traceability](../instructions/traceability.instructions.md), Blocking first. Omit it only when nothing is missing.

The full dependency list and per-dependency labels live in the program/job file; do not restate them in chat.
