# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repository is

This is a **GitHub Copilot customization repository**, not a traditional application. It contains:
- **Agent**: `cobol-analyst.agent.md` — a Copilot agent for analyzing mainframe artifacts
- **Prompts**: Five specialized prompts (`/analyze-change`, `/document-program`, `/log-anomaly`, `/project-analysis`, `/revalidate-analysis`)
- **Instructions**: Domain checklists (COBOL, JCL, DB2, VSAM, CICS, MQ) and core rules (evidence labels, traceability, output formats, security)
- **Guides**: User documentation for setup and workflow

There are no build commands, tests, or dependencies to install. Changes here affect Copilot Chat behavior in VS Code.

## Repository structure

**`simple-agents/.github/`** — Copilot's auto-discovery folder:
- `copilot-instructions.md` — Global rules (evidence labels, no-fabrication, traceability, security, wording standards); attached to every request
- `agents/` — Agent definitions; loaded when selected in Copilot Chat
- `prompts/` — Prompt definitions; available as `/commands` in chat
- `instructions/` — Domain checklists and output specifications

**`guide/`** — User-facing documentation (not loaded by Copilot; for humans):
- `01-getting-started.md` — Multi-root workspace setup, prerequisites
- `02-agent.md` — Cobol-analyst workflow and capabilities
- `03-prompts.md` — Per-prompt purpose and use cases
- `04-project-workflow.md` — Iterative refinement and `Required next` handling
- `05-reading-the-outputs.md` — How to interpret analysis output files
- `06-customization.md` — Adjusting `applyTo` patterns and project-context files
- `07-troubleshooting.md` — Common issues and solutions

**`README.md`** — Quick reference for setup, daily flow, output files, and troubleshooting

## Core architectural decisions

**No mainframe access from the repo.** The agent and prompts run in Copilot Chat with local file access only. Users retrieve mainframe source (raw COBOL, copybooks, JCL, DDL) via Zowe Explorer into a local `programs/` folder, convert business documents to Markdown into `documents/`, and request analysis. The agent reads these local files and writes outputs (typically into `analysis/` at the root of the user's workspace folder).

**Evidence-based analysis.** Every claim, finding, and traceability link gets a label (Confirmed, Inference, Unknown) and often a confidence score. Rules are in `copilot-instructions.md` and `instructions/traceability.instructions.md`. This is non-negotiable for correctness.

**No fabrication.** The agent will not invent programs, tables, datasets, or return codes. Missing artifacts are listed in `Required next:` with `Blocking` (must have) and `Non-blocking` (nice to have) classifications. Users then retrieve them and re-run the prompt.

**Multi-root workspace pattern.** Users clone this repo once and add their analysis folder as a second workspace root in VS Code. This lets Copilot discover `simple-agents/.github/` without copying (and without getting out of sync). Fallback: copy `simple-agents/.github/` into the analysis folder root if multi-root does not work.

**Output file formats.** Analysis outputs are Markdown files placed in a user-specified or auto-discovered folder. Each file serves a distinct purpose: `analysis-index.md` for overview/traceability/missing items, `programs/` or `jobs/` subdirs for detailed artifacts, `impact.md` / `tasks.md` / `diagrams.md` when needed. For projects, a flat structure (`01_overview.md` through `07_anomalies.md`) replaces the single-artifact structure.

## Key files to understand before editing

**`copilot-instructions.md`** — The core ruleset. Every rule here (evidence labels, missing-item handling, fixed wording, security, style) applies to all agent and prompt behaviors. Changes here cascade; test their effects across all five prompts.

**`agents/cobol-analyst.agent.md`** — The agent's system prompt. Defines workflow (Confirmed/Inference/Unknown separation), impact classification, checklist routing (which domain checklist for which artifact type), response modes (chat vs. file output), and change control (agent changes code only when explicitly asked).

**`prompts/*.prompt.md`** — Each prompt selects `cobol-analyst` and frames a specific question. `/analyze-change` is for change requests; `/document-program` for stand-alone artifact documentation; `/project-analysis` for multi-artifact project flows; `/revalidate-analysis` for re-checking after source or requirements change; `/log-anomaly` for test anomaly tracking.

**`instructions/analysis-output.instructions.md`** — Defines where outputs are written, which files are created (and when), template content per file, and version-history format. Users control output folder via a path in the prompt, or the agent auto-discovers from an existing `analysis-index.md`, or uses `analysis/<slug>/` at workspace root.

**`instructions/project-output.instructions.md`** — Like above, but for `/project-analysis` (the `01`-`07` file structure).

**`instructions/{cobol,jcl,db2,vsam,cics,mq}.instructions.md`** — Domain checklists. The agent selects the right one(s) based on what it sees in the code (PROGRAM-ID, EXEC SQL, EXEC CICS, etc.); `applyTo` patterns are a bonus. If you see a new domain pattern in the code that the current checklist misses, add it to `applyTo`.

## What to change and what not to change

**Safe to edit:**
- Checklist content in `instructions/` — add findings, clarify reasoning, add patterns to `applyTo`
- Prompt text in `prompts/` — refine the framing or question, add context
- Rules in `copilot-instructions.md` — as long as they tighten evidence/traceability requirements or clarify wording; never weaken the rules
- `guide/` markdown — user documentation; changes here never affect Copilot's behavior

**Do not edit without deep consideration:**
- Agent workflow in `agents/cobol-analyst.agent.md` — this orchestrates the entire analysis flow; changes can break output structure or violate evidence rules
- Output folder/file selection logic in `instructions/analysis-output.instructions.md` and `instructions/project-output.instructions.md` — affects where users find their outputs
- `copilot-instructions.md` rules (Confirmed/Inference/Unknown, no-fabrication, traceability) — these are foundational; weakening them breaks the trustworthiness of analyses

**Verify after any change:**
Run a test request (e.g., `/analyze-change test-change analyze example COBOL code` with a small local program) and check:
1. The output folder is where expected
2. Evidence labels (Confirmed, Inference, Unknown) are applied correctly
3. The checklist matched and ran
4. `Required next:` is properly formatted
5. No fabrication occurred (no invented programs, datasets, return codes)

## Common tasks

**Adding a new domain checklist:** Create `instructions/<domain>.instructions.md` with appropriate `applyTo` patterns (file extensions or folder names). Use `cobol.instructions.md` as a template. Make sure the checklist fits the agent's impact-classification and response-mode logic (defined in the agent).

**Adjusting `applyTo` patterns for your organization's file naming:** Edit the `applyTo` line in each domain checklist. Patterns are case-insensitive glob patterns; a pattern without `**/` gets one prepended. Never use `**`, `**/*`, `*`, or `**/*.md` alone (they waste context). Reference: `guide/06-customization.md`.

**Testing a prompt or agent change locally:** The easiest flow: in VS Code, open this repo and a local analysis folder in a multi-root workspace. In Copilot Chat, select `cobol-analyst`, run a test prompt with a small example, and check the output against the rules in `copilot-instructions.md`.

**Updating evidence or traceability rules:** Edit `copilot-instructions.md` or `instructions/traceability.instructions.md`, then re-test all five prompts to ensure the changes apply correctly and no evidence label is missed or misclassified.

## Important rules to enforce

- **Evidence labels are mandatory:** Every claim, table row, and finding must be labeled Confirmed, Inference, or Unknown. No exceptions for brevity.
- **Confidence scores:** Significant Inference items and overall-analysis Inference scores must include a 0–100 score and a one-line justification.
- **No invented artifacts:** The agent will never guess the name or existence of a program, copybook, table, dataset, or queue. Missing items go in `Required next:`.
- **Security first:** No passwords, credentials, private keys, or connection secrets. No production data; use masked/synthetic data in examples.
- **Fixed wording:** `To be confirmed` (with Unknown), `Not validated in the current environment.` (with recommendations), distinct status terms (Implemented, Reviewed, Compiled, Tested, Production validated — never interchanged).

## References

- README.md — Quick reference for all sections
- guide/ — Full user guides, setup, and troubleshooting
- copilot-instructions.md — Every rule the agent follows
- agents/cobol-analyst.agent.md — Agent workflow and logic
- instructions/traceability.instructions.md — Provenance, citation, `Required next:` format specifications
