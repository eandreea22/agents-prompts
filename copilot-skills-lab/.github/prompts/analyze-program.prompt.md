---
name: analyze-program
description: Analyze a single COBOL program or JCL job. Thin wrapper that activates the orchestrator with cobol-analysis or jcl-analysis as entry.
argument-hint: Program name, job name, or file path
agent: orchestrator
tools: ['read', 'search', 'edit', 'todo']
---

Analyze the program or job named by the user. Routes to the orchestrator in `copilot-skills-lab/.github/agents/orchestrator.agent.md`. The orchestrator selects the entry skill based on content: `cobol-analysis` for COBOL, `jcl-analysis` for JCL.

## Input

- Subject is the text after `/analyze-program`: a program id, a job name, or a file path.
- If empty or names more than one artifact, ask one question: which single program or job to analyze.

## Flow

1. Orchestrator reads the request. Detects artifact type by content markers (PROGRAM-ID / `//<name> JOB` / etc.).
2. Entry skill activates: `cobol-analysis` or `jcl-analysis`.
3. Entry skill executes its steps, escalating to sibling skills as needed (`copybook-analysis` for copybooks; `impact-analysis` if the request includes "what else is affected"; `documentation-generation` for output).
4. `documentation-generation` writes files and renders the chat answer.

## Final answer (produced by documentation-generation)

Start with the output root path. Then:

1. **Documented:** the program or job, its type, and the file read.
2. **Files written:** created or updated files.
3. **Dependencies:** counts (`N found locally, M not available`). Name only the not-available dependencies; those feed `Required next:`.
4. **Confidence:** label and 0-100 score, with a one-line justification.
5. **`Required next:`** in the full format from `../../shared/templates/required-next-format.md`, Blocking first.

Full dependency list, per-dependency labels, and findings live in the files; do not restate them in chat.
