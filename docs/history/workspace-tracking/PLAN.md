# Plan

> **Archived 2026-12-09.** Pre-restructure project tracking from the local development workspace, superseded by the current repository documentation.
> Paths named below, such as `simple-agents/...`, `copilot-skills-lab/...` and `agents-prompts/`-relative paths, no longer exist, and links outside this folder no longer resolve. The body is kept unchanged as a record.

## Goal

Build the AI-assisted COBOL/mainframe analysis and documentation workspace described in [project_description.md](../project_description.md#mission). The corporate runtime is GitHub Copilot in VS Code with Zowe Explorer and the existing source-to-Markdown converter. Claude Code is the local development environment only.

## Phases

Phase names follow the Initial Improvement Mission in [project_description.md](../project_description.md#initial-improvement-mission).

| ID | Phase | Exit criteria | Tasks |
|---|---|---|---|
| PH-1 | inventory existing files | Every file in the workspace is listed in [ANALYSIS.md](ANALYSIS.md#inventory); converter location known or recorded as Unknown | T-001, T-002 |
| PH-2 | understand current architecture | Current architecture and the relationship between the legacy agent and prompt are documented | T-003 |
| PH-3 | identify duplication, contradictions, weak instructions, obsolete formats, missing docs, and context risks | Findings are recorded with labels and linked to tasks; rules to preserve are listed | T-004, T-005 |
| PH-4 | verify current Claude Code and Copilot best practices | Each mechanism the target uses is checked against official docs, with source URL and date | T-006, T-007, T-008, T-022 |
| PH-5 | propose the target architecture | Target layout and file responsibilities are approved; deliverable home decided (D-007, decided 2026-10-05) | T-009, T-010 |
| PH-6 | maintain this `CLAUDE.md` | CLAUDE.md holds stable guidance only and links here (D-003) | T-011 |
| PH-7 | progressively improve Copilot instructions, agents, reusable workflows/skills, docs, conversion integration, output standards, traceability, progress, and decisions | Corporate-facing artifacts migrated and verified by a dry run against SC-1..SC-8 | T-012 to T-021, T-023 to T-026 |

## Milestones

Status as of 2026-10-05.

| ID | Milestone | Reached when | Status |
|---|---|---|---|
| M-1 | Baseline | PH-1, PH-2, PH-3 exit criteria met | Done |
| M-2 | Verified practices | PH-4 exit criteria met | Done (T-008 closed) |
| M-3 | Target architecture approved | PH-5 exit criteria met and the user approves T-009 | Done: D-013 accepted by the user 2026-10-05 ([ARCHITECTURE.md](ARCHITECTURE.md)) |
| M-4 | Copilot artifacts migrated to `agents-prompts/.github/` | T-012, T-013, T-014, T-015 done | Done: committed as c718752 and pushed to `origin/main` by the user (T-026) |
| M-5 | End-to-end dry run on sample workspace | T-020 done against the T-018 synthetic sample workspace | Partial: simulated runs only (all results Inference): T-020 for SC-1..SC-8, and 2026-10-06 for the project prompts (TC-1..TC-10, fixes in T-031); real Copilot run is T-023 |

## Success criteria coverage

Wording from [Definition of Success](../project_description.md#definition-of-success): "A developer in the restricted corporate environment can:"

| ID | Criterion | Phases | Tasks |
|---|---|---|---|
| SC-1 | retrieve only the mainframe artifacts needed through Zowe | PH-5, PH-7 | T-009, T-021, T-020 |
| SC-2 | convert them using the existing Markdown workflow | PH-1, PH-7 | T-002, T-017, T-021, T-020 |
| SC-3 | use GitHub Copilot in VS Code for structured evidence-based analysis | PH-4, PH-7 | T-006, T-012, T-013, T-014, T-016, T-020 |
| SC-4 | discover dependencies progressively | PH-7 | T-014, T-015, T-020 |
| SC-5 | request precise missing context | PH-7 | T-014, T-015, T-020 |
| SC-6 | generate traceable technical documentation | PH-7 | T-015, T-017, T-020 |
| SC-7 | perform impact/change analysis without inventing unavailable system details | PH-7 | T-012, T-014, T-015, T-016, T-020 |
| SC-8 | revalidate the analysis over time | PH-7 | T-015, T-017, T-020 |

Current gap status per criterion is in [ANALYSIS.md](ANALYSIS.md#gap-analysis).

## Corporate environment

Reported by the user on 2026-10-05. Labels follow D-005. Feeds T-006 and T-007, which check target Copilot formats for this version.

| Item | Value | Label |
|---|---|---|
| VS Code version | 1.108.2 (user checked Help > About; an earlier report of "25.3.0" was superseded, T-022) | Confirmed (user) |
| GitHub Copilot Chat extension | 0.36.2 | Confirmed (user) |
| Agent mode | Available | Confirmed (user) |
| Custom agents | The user can use any custom agent | Confirmed (user) |
| Models | Several available; the user primarily uses Claude Sonnet 5 | Confirmed (user) |
| Policy limits on tools, MCP servers, and Agent Skills | Not reported | Unknown |
| Zowe Explorer | Part of the corporate runtime per [Environment Boundary](../project_description.md#environment-boundary) | Confirmed |
| Source-to-Markdown converter | In a corporate folder, not available in this workspace; converts all source file types to Markdown; exact output format and conventions not known (D-006) | Confirmed (location, input, output type); Unknown (format) |

## Out of scope

- Replacing the existing converter without a demonstrated need (see [Source-to-Markdown Rules](../project_description.md#source-to-markdown-rules)); depending on converter internals (D-006).
- Access to corporate or production mainframe resources from this workspace.
- Real or sanitized mainframe samples for now; synthetic only (D-010).
- Installing skills, MCP servers, or plugins without explicit user approval.
- Committing or pushing to the `agents-prompts` remote without the user's explicit approval each time (D-007).

## Open inputs

These need user input or approval.

| Input | Blocks | Record |
|---|---|---|
| Run the real dry run in corporate VS Code 1.108.2 | M-5 (full), risks R-1, R-3, R-7, R-8 | T-023 |
| Corporate policy limits on tools, MCP servers, and Agent Skills (see [COPILOT_FORMATS.md](COPILOT_FORMATS.md#unknown-items)); can be observed during T-023 | Nothing blocking; risk R-4 | [Corporate environment](#corporate-environment) |

### Resolved inputs

| Input | Answer (2026-10-05) | Record |
|---|---|---|
| Converter location, input/output format, and docs | Corporate folder outside this workspace; any source type in, Markdown out; exact format Unknown | T-002, D-006, F-012 |
| Real sanitized or synthetic sample workspace | Synthetic only for now | T-018, D-010 |
| Deliverable home and ownership of the `eandreea22` remote | `agents-prompts/`; owner is the user's colleague | T-010, D-007, F-014 |
| Whether to `git init` the COBOL_MD_TESTS root | Moot: deliverables go in `agents-prompts/` | D-007, D-009 |
| Keep the 0-100 confidence scale | Kept, with three labels only | T-016, D-005 |
| Corporate VS Code / Copilot versions | VS Code 1.108.2 (Help > About); Copilot Chat 0.36.2 | T-022, [Corporate environment](#corporate-environment) |
| Review of the preserve list | Approved with changes: six items added, seven adjusted | T-005, [ANALYSIS.md](ANALYSIS.md#preserve-list) |
| Approve the target architecture | Accepted | D-013, T-009, M-3 |
| Stricter Confirmed definition (user statements become Inference) | Accepted; developer-stated dataset, member, and retrieval date stay Confirmed | D-005 amendment, F-022, F-030, T-024 |
| Removal of the legacy files `agent cobol` and `prompt project analysis` | Approved; removed in c718752 | D-014, T-025 |
| Commit and push of the `agents-prompts/` changes | Committed as c718752; pushed to `origin/main` by the user | D-007, T-026 |
