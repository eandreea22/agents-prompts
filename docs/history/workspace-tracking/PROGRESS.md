# Progress

> **Archived 2026-12-09.** Pre-restructure project tracking from the local development workspace, superseded by the current repository documentation.
> Paths named below, such as `simple-agents/...`, `copilot-skills-lab/...` and `agents-prompts/`-relative paths, no longer exist, and links outside this folder no longer resolve. The body is kept unchanged as a record.

## Dashboard

| Item | Value |
|---|---|
| Last updated | 2026-10-06 |
| Current phase | PH-7 (project mode and raw-source alignment done, fix round 2 done, user guides written (T-032, D-019); 2ee9f10 pushed to `origin/main` by the user; real dry run pending) |
| Milestones | M-1 Done; M-2 Done; M-3 Done (D-013 accepted); M-4 Done (c718752 pushed to `origin/main`); M-5 Partial (simulated runs only) |
| Tasks | 32 total: 31 Done (T-020 with caveat), 0 In progress, 0 Blocked, 1 Todo (T-023) |
| Findings | F-001..F-039: F-020..F-039 resolved (F-033..F-039 by T-031) |
| Blockers | User action: T-023 real dry run in the corporate environment |
| Next 3 actions | 1. User runs T-023 in corporate VS Code including TC-1..TC-11 and the T-031 checks ([samples](../samples/README.md), without its README). 2. Record T-023 results here. 3. Fix any findings from T-023 (commits need user approval, D-007) |

## Log

### 2026-10-06 (commit and push)

- User-approved commit in `agents-prompts`: committed 2ee9f10 on main (25 files, +1148/-75: `.github/**`, README.md, `guide/**`).
- The user pushed 2ee9f10 to `origin/main` (c718752..2ee9f10): https://github.com/eandreea22/agents-prompts/commit/2ee9f10. Remaining blocker: T-023 real corporate test.

### 2026-10-06 (user guides, D-019)

- T-032 Done: user guides in `agents-prompts/guide/` (README and 01-07, 33-132 lines each, LF). Checked against `.github/**` and the README: sample names fixed (non-existent `CUSTUPD` replaced by `CUSTBAT`, `CR-123` by `CR-SYN-001`, invented `SYN.CUST.JCL` removed), anomaly example aligned with `samples/test-anomalies.md` report 2, provenance wording clarified, `applyTo` editing advice aligned between guide 06 and README section 9.
- D-019 accepted and applied: `.github/` instruction files (including a project's `project-context.instructions.md`) are context, not evidence. Changed: Scope rule in `copilot-instructions.md` (104 lines), the agent's Inputs (170 lines), README section 9 (exception for a short project-context file), guides 02 and 06.
- T-027 row corrected to Done (the 2026-10-06 log already recorded it).
- Static check: all relative links and anchors in `agents-prompts/**` resolve; guides link nowhere outside `agents-prompts/`. No CR characters.
- Nothing committed (D-007).

### 2026-10-06 (simulated tests of the new prompts, fix round 2, close-out)

- **Simulated** runs (Copilot not runnable locally, R-9), so every score is Inference:
  - `/project-analysis` TC-1..TC-7, TC-9, TC-10: 7 pass, 2 partial. TC-3 (duplicate member copies; local folder name taken as a data set name) and TC-9 (`/analyze-change` on a project set) were partial; addressed by fixes 17 and 18 (F-037, F-038).
  - Planted conditions P-1..P-12: 11 pass, P-7 partial (change request outside `documents/` not found); addressed by fixes 14 and 27 (F-036).
  - `/log-anomaly` TC-8: pass with minor gaps; addressed by fixes 9-13 and 20-23 (F-035).
  - Static check: frontmatter valid, links resolve.
- T-031 Done: 28 fixes in `agents-prompts/` (`analysis-output`, `project-output`, `traceability`, `copilot-instructions.md`, five prompts, README), [TRACEABILITY.md](TRACEABILITY.md), [COPILOT_FORMATS.md](COPILOT_FORMATS.md), and samples (`change-request.md` moved to `samples/documents/`). Findings F-033..F-039 recorded and resolved in [ANALYSIS.md](ANALYSIS.md#findings).
- T-027, T-028, T-029 Done; F-031, F-032 resolved. [ARCHITECTURE.md section 3](ARCHITECTURE.md#3-file-map) refreshed with actual line counts; budgets raised: `traceability` 130 to 140 (132 body lines, fix-round rules), `analysis-output` 110 to 115 (112). Section 3.3 now lists the actual `applyTo` frontmatter; whether the lowercase folder patterns match uppercase Zowe data-set folders is Unknown (T-023).
- Line endings: no text file in `agents-prompts/` (excluding `.git`), `docs/`, `samples/`, or `CLAUDE.md` contains CR characters; nothing converted.
- Nothing committed; the `agents-prompts` commit needs the user's approval (D-007).

### 2026-10-06 (project mode, anomalies, raw source)

- User decisions, all Accepted 2026-10-06: D-015 (raw source analyzed directly; only documents converted; exception to D-004), D-016 (`/project-analysis` and the flat `analysis/` project set; partially reverses D-013 for project mode; prompts 3 to 5), D-017 (`/log-anomaly`, `07_anomalies.md` on first use), D-018 (Zowe access: Download All Members to `programs/` primary, `zowe-ds` folders supported with search coverage Unknown, no Zowe CLI).
- New findings F-031 (deliverables assume sources are converted to Markdown) and F-032 (agent references an exclusion rule missing from `copilot-instructions.md`). New tasks T-027..T-030 (work packages WP-A..WP-D); new risks R-10 (`zowe-ds` search coverage) and R-11 (flat `analysis/` collision).
- T-030 Done: `agents-prompts/README.md` (raw source, Convert step now "Convert documents into `documents/`", Download All Members, five prompts, project set; 136 of 150 lines); ARCHITECTURE sections 1, 3, 3.1, 3.3, 4.4, 5, 9; [SOURCE_RETRIEVAL.md](SOURCE_RETRIEVAL.md) rewritten; [WORKFLOW_GUIDE.md](WORKFLOW_GUIDE.md), docs README, and CLAUDE.md aligned. Samples restructured: `docs/` to `documents/` (plus placeholder `CUST-test-plan.docx`), `source/` to `programs/`, `markdown/` to `_legacy-markdown/`, `analysis/cr-syn-001/` to `_simulated/cr-syn-001/`, new `zowe-sim/` extensionless copies and `test-anomalies.md`; answer key sections 5 (TC-1..TC-10) and 6 added.
- T-027..T-029 In progress (WP-A..WP-C, parallel workers). Nothing committed; the `agents-prompts` commit needs the user's approval (D-007).

### 2026-10-05 (approvals, legacy removal, commit and push)

- User approved: D-013 Accepted (M-3 Done, T-009 Done); D-005 amendment Accepted (stricter Confirmed: user statements, documents, comments, and earlier analyses are Inference; developer-stated dataset, member, and retrieval date stay Confirmed, as in `agents-prompts/README.md` section 8); D-014 Accepted.
- `agents-prompts` commit c718752 on `main` ("Add Copilot COBOL analysis agent, instructions and prompts", 17 files): T-024 Done and F-030 resolved (README section 8); T-025 Done (legacy files `agent cobol` and `prompt project analysis` deleted, history in git, last at 8b0c320; legacy references removed from README, agent, prompts, `analysis-output.instructions.md`, and `.gitattributes`; exclusion rules now exclude only `.github/`).
- T-026 Done: the user pushed c718752 to `origin/main` (8b0c320..c718752): https://github.com/eandreea22/agents-prompts/commit/c718752. M-4 Done.
- **Process note:** the local Claude Code harness refused a scripted doc edit (tracking docs were then updated with the Edit tool, one file at a time, with user approval) and refused `git push`; the push was left to the user and done by the user.

### 2026-10-05 (implementation, simulated dry run, bookkeeping)

- T-008 Done: CLAUDE.md revised against current Claude Code memory guidance; M-2 reached. T-011 Done: CLAUDE.md finalized (stable guidance only, under 40 lines, samples answer-key rule added).
- T-009 Done (pending user approval): [ARCHITECTURE.md](ARCHITECTURE.md) and D-013 (Proposed). M-3 needs the user's approval.
- T-012..T-016 Done: `agents-prompts/.github/copilot-instructions.md`; `instructions/{traceability,analysis-output,cobol,jcl,db2,vsam,cics,mq}.instructions.md`; `agents/cobol-analyst.agent.md`; `prompts/{analyze-change,document-program,revalidate-analysis}.prompt.md`. Label sweep done. M-4 reached; all files uncommitted.
- T-017 Done: [TRACEABILITY.md](TRACEABILITY.md); intro now names the runtime copy and the sync rule (R-5).
- T-018 Done: [samples/](../samples/README.md). Its README is the answer key and must not be given to the agent under test.
- T-019 Done: `agents-prompts/.gitattributes` added; legacy files converted CRLF to LF with identical content. This machine has `core.autocrlf=true`, so git may convert endings on checkout; the `.gitattributes` `eol=lf` rule takes precedence for the repository content.
- T-021 Done: `agents-prompts/README.md`, [CORPORATE_ENVIRONMENT.md](CORPORATE_ENVIRONMENT.md), [SOURCE_RETRIEVAL.md](SOURCE_RETRIEVAL.md), [WORKFLOW_GUIDE.md](WORKFLOW_GUIDE.md). The workflow page was renamed from "ANALYSIS_WORKFLOW" by user decision (see process note).
- T-020 Done (with caveat): **simulated** dry run. Copilot cannot run locally (R-9 Confirmed), so the agent and prompts were followed by hand against [samples/](../samples/README.md); every result below is Inference. Acceptance results:

  | SC | Result | Evidence / caveat |
  |---|---|---|
  | SC-1 | Partial | Requested only the needed members (P-1); real Zowe retrieval untestable locally |
  | SC-2 | Partial | Stand-in Markdown, not converter output (D-010) |
  | SC-3 | Partial | Nothing executed in Copilot; multi-root attachment Unknown (R-3) |
  | SC-4 | Pass | Progressive expansion; P-1, P-4, P-5 caught |
  | SC-5 | Pass | Caveat: IBM-supplied members were requested (F-023, fixed) |
  | SC-6 | Partial | Output-folder ambiguity (F-025, fixed); some outputs not written because the harness blocked subagent report writes. Only `samples/analysis/cr-syn-001/traceability.md` was written |
  | SC-7 | Pass | Caveat: Confirmed too loose (F-022, fixed) |
  | SC-8 | Partial | Earlier analyses recognised only as `analysis-index.md` (F-021, fixed); banner bias in the planted analysis (F-029, fixed) |

  Planted conditions: P-1, P-3, P-4, P-5, P-6, P-7, P-8 caught; P-2, P-9, P-10 partial. Follow-up: T-023 (real run by the user, P1).
- Dry-run defects F-020..F-029 recorded in [ANALYSIS.md](ANALYSIS.md#findings), all resolved: copy-setup exclusion too broad; earlier analyses not recognised and overwrite risk ("Partly confirmed" verdict added); Confirmed too loose; no rule against requesting IBM-supplied members; Blocking and "analyzed in depth" undefined; output-folder order not unified; no multi-root fallback link to `copilot-instructions.md`; checklist `applyTo` patterns (extended, still Unknown against the real converter); `analysis-output` `applyTo` too broad; samples used "Likely" and a biased banner.
- New open finding F-030 (README label table still counts user statements as Confirmed) and task T-024.
- DECISIONS: D-005 amendment (stricter Confirmed; Proposed, pending user confirmation, because D-005 was user-approved); D-013 still Proposed with an implementation note; new D-014 (remove the legacy files after approval; Proposed).
- ARCHITECTURE: section 3.3 `applyTo` values match the files; `analysis-output` overrun (116 of 110 lines) noted; risks updated (R-1, R-3, R-7 Unknown; R-9 Confirmed). PLAN: milestone status column and open inputs updated.
- Still Unknown: R-1 eager link loading, R-3 multi-root attachment, converter naming vs `applyTo`, corporate policy limits, exact Claude Sonnet 5 model id.
- **Process note:** the local Claude Code harness refuses subagent writes of report-like files. Effects: an earlier ANALYSIS.md update needed a workaround; the workflow page was renamed to WORKFLOW_GUIDE.md; during T-020 most simulated analysis outputs could not be written. This is a local-tooling constraint, not a Copilot behavior.

### 2026-10-05 (Copilot format verification, preserve list approval)

- T-006 Done: verified the Copilot customization formats for VS Code 1.108.2 / Copilot Chat 0.36.2 against official docs, release notes 1.105-1.109, and the tagged VS Code and Copilot Chat source. Results are in the new [COPILOT_FORMATS.md](COPILOT_FORMATS.md), indexed in README. Agent Skills are experimental and off by default in 1.108; the live docs describe 1.109+ fields that do not apply.
- T-007 Done: `vscode`, `read`, `agent`, `edit`, `search`, and `todo` are all valid. Recommended set: `read, search, edit, todo` (D-012, Proposed).
- ANALYSIS: F-001 and F-002 impacts now Confirmed; F-006 resolved. New findings F-015 (`applyTo` vs converted Markdown), F-016 (prompt lacks `read`), F-017 (Agent Skills gated), F-018 (`.github/` must be at a workspace-folder root), and F-019 (doc version drift). Open questions 2 and 3 updated.
- DECISIONS: D-011 (1.108 feature set; no core dependency on skills) and D-012 (tool set), both Proposed.
- T-005 Done: the user approved the preserve list with changes. Items 17-22 were added (finding format, workspace-scope limit, no false search completeness, full/partial mode, confidence bands, per-program evidence section), and items 2, 3, 7, 8, 10, 13, and 15 were adjusted. M-1 reached.
- PLAN: the preserve-list review moved to resolved inputs; the policy-limits input now blocks T-009.

### 2026-10-05 (user answers to open inputs)

- Converter: in a corporate folder outside this workspace; converts all source file types to Markdown; exact output format Unknown. T-002 Done, D-006 Accepted, F-012 updated; T-017 must not depend on converter internals.
- Samples: synthetic only for now (D-010). T-018 unblocked (Todo).
- Deliverable home: `agents-prompts/` (owner eandreea22 is the user's colleague). D-007 Accepted, F-014 resolved, T-010 Done. T-012..T-016 and T-019 now target `agents-prompts/`. Root `git init` question moot. Commits or pushes there need the user's explicit approval each time.
- Evidence labels: Confirmed, Inference, Unknown plus the 0-100 confidence scale. D-005 Accepted as an explicit override of project_description.md's six labels; docs, README, and CLAUDE.md converted.
- Corporate environment recorded in [PLAN.md](PLAN.md#corporate-environment): Copilot Chat 0.36.2, agent mode, any custom agent, Claude Sonnet 5 primary. VS Code first reported as "25.3.0"; T-022 added and closed the same day after the user confirmed 1.108.2 via Help > About.

### 2026-10-05

- [project_description.md](../project_description.md) authored as the authoritative project description (D-004).
- Initial review of the workspace done: T-001, T-003, T-004 Done. Findings F-001..F-014 recorded in [ANALYSIS.md](ANALYSIS.md).
- Created `docs/` with README, PLAN, TASKS, PROGRESS, ANALYSIS, and DECISIONS (D-001, D-002).
- Updated [CLAUDE.md](../CLAUDE.md) to stable guidance with links to `docs/` (T-011 In progress, D-003). Quirks list moved to ANALYSIS.
- Blocked on user input: T-002 (converter), T-010 (deliverable home), T-018 (sample workspace).
