# Decisions

> **Archived 2026-12-09.** Pre-restructure project tracking from the local development workspace, superseded by the current repository documentation.
> Paths named below, such as `simple-agents/...`, `copilot-skills-lab/...` and `agents-prompts/`-relative paths, no longer exist, and links outside this folder no longer resolve. The body is kept unchanged as a record.

Decision records as required by [Repository Maintenance](../project_description.md#repository-maintenance). Status: Open, Proposed, Accepted, Superseded. Scope: local development, corporate runtime, or both. Supersede a record by adding a new one; do not rewrite accepted records.

## D-001: Project tracking docs live in root `docs/`

- **Date:** 2026-10-05
- **Status:** Accepted
- **Context:** The project needs tracking for tasks, progress, analysis, and decisions. [project_description.md](../project_description.md#documentation-structure) lists `docs/` in the likely target layout.
- **Decision:** Put tracking files in `docs/` at the COBOL_MD_TESTS root.
- **Alternatives:** Inside `agents-prompts/` (separate repo with an external remote, F-014); a hidden folder.
- **Consequences:** Tracking stays separate from the legacy artifacts and from future `.github/` files.
- **Scope:** Local development.

## D-002: Separate files per concern

- **Date:** 2026-10-05
- **Status:** Accepted
- **Context:** Plan, tasks, progress, analysis, and decisions change at different rates.
- **Decision:** One file each: PLAN, TASKS, PROGRESS, ANALYSIS, DECISIONS, plus a README index.
- **Alternatives:** A single tracking file; one file per task.
- **Consequences:** Smaller diffs and targeted reads; cross-references by ID are required.
- **Scope:** Local development.

## D-003: CLAUDE.md holds stable guidance only

- **Date:** 2026-10-05
- **Status:** Accepted
- **Context:** [project_description.md](../project_description.md#repository-maintenance) says not to use CLAUDE.md as a progress log.
- **Decision:** CLAUDE.md contains stable guidance and links to `docs/`. Progress, findings, and decisions go in `docs/`.
- **Alternatives:** Keep status notes in CLAUDE.md.
- **Consequences:** CLAUDE.md stays short and loads less context per session.
- **Scope:** Local development.

## D-004: project_description.md is authoritative

- **Date:** 2026-10-05
- **Status:** Accepted
- **Context:** CLAUDE.md, the legacy agent, and the legacy prompt disagree on several rules (F-004, F-013).
- **Decision:** [project_description.md](../project_description.md) is the authoritative statement of mission, rules, and success criteria. Other files link to it instead of restating it.
- **Alternatives:** Treat CLAUDE.md as authoritative.
- **Consequences:** Conflicts are resolved in favor of project_description.md; it changes only by explicit user edit.
- **Scope:** Both.

## D-005: Three evidence labels plus a 0-100 confidence scale

- **Date:** 2026-10-05
- **Status:** Accepted
- **Context:** Three label systems are in use (F-004). The user decided on 2026-10-05 to keep the 0-100 confidence scale and to use only three evidence labels.
- **Decision:** Use exactly three evidence labels in all docs and corporate-facing artifacts:
  - **Confirmed:** directly evidenced in a referenced source (code, converted Markdown, file, or user statement).
  - **Inference:** reasoned from evidence, not directly stated.
  - **Unknown:** not determinable from the available artifacts. Includes items not yet analyzed and assumptions; state which one applies (for example "Unknown (not analyzed)" or "Unknown (assumed: ...)").

  Keep the 0-100 confidence scale (bands from `prompt project analysis:439-445`) as an optional companion to the label (most useful for Inference); it never replaces the label.
- **Override:** This deliberately overrides the six-label list in [Evidence Standard](../project_description.md#evidence-standard) by explicit user decision. It is the one recorded exception to D-004; project_description.md itself is not edited.
- **Mapping of older labels:**

  | Old label | Source | New label |
  |---|---|---|
  | Confirmed | project_description.md, `agent cobol`, `prompt project analysis` | Confirmed |
  | Likely | project_description.md, `agent cobol` | Inference (use the confidence scale for strength) |
  | Inference | project_description.md, `prompt project analysis` | Inference |
  | Assumption | project_description.md, `agent cobol` | Unknown (assumed: ...) |
  | Unknown | project_description.md, `agent cobol` | Unknown |
  | Not analyzed | project_description.md, `agent cobol` | Unknown (not analyzed) |
  | Open Question | `prompt project analysis` | Unknown, raised through the missing-artifact protocol |

- **Alternatives:** The six labels from project_description.md; each file's own vocabulary (previous CLAUDE.md rule); the percentage scale as the primary signal.
- **Consequences:** The agent and prompt are migrated to the three labels (T-016). The docs in `docs/` and CLAUDE.md use the three labels from 2026-10-05.
- **Scope:** Both.
- **Amendment (2026-10-05, Accepted 2026-10-05, approved by user):** the simulated dry run showed that Confirmed was too loose (F-022). Stricter definition, applied in `agents-prompts/.github/copilot-instructions.md`, `agents-prompts/README.md` section 8, and [TRACEABILITY.md](TRACEABILITY.md#1-ground-rules):
  - **Confirmed:** directly evidenced in the code, JCL/PROC, copybook, or DDL/resource definition itself (original or converted Markdown), with that artifact cited.
  - A statement supported only by code comments, specifications or other documents, earlier analyses, or a **user statement** is **Inference** at most, with its source named. A user statement no longer counts as Confirmed. Exception: provenance fields that only the developer can see (dataset, member, retrieval date) stay Confirmed when the developer states them ([TRACEABILITY.md section 2](TRACEABILITY.md#2-provenance-record)).
  - When documentation and code disagree, the code is authoritative for current behavior, and the conflict goes to `Required next:` as a stakeholder decision.

  The original Decision text above is kept unchanged for history; where it differs, this amendment applies. The exception for developer-stated provenance (dataset, member, retrieval date) is kept, as in `agents-prompts/README.md` section 8. Follow-up done: `agents-prompts/README.md` section 8 aligned (F-030 resolved, T-024 Done, commit c718752).

## D-006: Keep the existing converter

- **Date:** 2026-10-05
- **Status:** Accepted
- **Context:** [Source-to-Markdown Rules](../project_description.md#source-to-markdown-rules) say to treat the converter as established. The user confirmed on 2026-10-05 that it lives in a corporate folder that is not available in this workspace and that it converts all source file types to Markdown (F-012).
- **Decision:** Keep the existing converter as-is and treat it as a black box. Its exact output format and conventions are Unknown. Propose changes only for a concrete, demonstrated limitation.
- **Alternatives:** Build a new converter; replicate the converter locally.
- **Consequences:** Provenance and traceability (T-017) must not depend on converter internals. Local samples cannot contain real converter output (D-010).
- **Scope:** Corporate runtime.

## D-007: Home for corporate-facing deliverables

- **Date:** 2026-10-05
- **Status:** Accepted
- **Context:** The legacy artifacts live in `agents-prompts/`, a separate repo whose remote is `eandreea22/agents-prompts` (F-014). The user confirmed on 2026-10-05 that the owner, eandreea22, is a colleague and that `agents-prompts` is the deliverable home.
- **Decision:** Copilot-facing deliverables (`.github/...`) go in `agents-prompts/`, under `agents-prompts/.github/`. Project-tracking docs stay in the COBOL_MD_TESTS root `docs/` (D-001 unchanged).
- **Alternatives:** (a) `.github/` at the COBOL_MD_TESTS root, with the root initialized as a git repo; (b) `.github/` inside `agents-prompts/` (chosen); (c) a new repository.
- **Consequences:** T-012..T-016 and T-019 target `agents-prompts/`. Committing or pushing to the colleague's repository requires the user's explicit approval each time. The question of running `git init` on the COBOL_MD_TESTS root is moot; the root stays a plain folder. Unblocks T-009.
- **Scope:** Both.

## D-008: Remove persona text from corporate agents

- **Date:** 2026-10-05
- **Status:** Proposed
- **Context:** The legacy agent and prompt use an expert persona (F-005). [Corporate Agent Design](../project_description.md#corporate-agent-design) rejects persona as a substitute for grounding.
- **Decision:** Replace persona text with explicit responsibilities, constraints, workflow, and evidence requirements.
- **Alternatives:** Keep a one-line role statement.
- **Consequences:** Smaller context; behavior defined by rules instead of identity (T-014, T-015).
- **Scope:** Corporate runtime.

## D-009: LF line endings and `.gitattributes`

- **Date:** 2026-10-05
- **Status:** Proposed
- **Context:** Legacy files use CRLF, new files use LF (F-011).
- **Decision:** Normalize text files to LF and add a `.gitattributes` with `* text=auto eol=lf`.
- **Alternatives:** Leave endings mixed; normalize to CRLF.
- **Consequences:** One-time diff noise when the legacy files are migrated. Per D-007, the `.gitattributes` goes in `agents-prompts/` (T-019).
- **Scope:** Both.

## D-010: Synthetic samples only for now

- **Date:** 2026-10-05
- **Status:** Accepted
- **Context:** The workspace has no COBOL, copybook, or JCL samples (F-012). The user decided on 2026-10-05 to use synthetic samples only for now.
- **Decision:** Build the sample workspace (T-018) from synthetic, made-up COBOL, copybooks, and JCL only. No real, sanitized, or production artifacts.
- **Alternatives:** Sanitized real artifacts; no samples until corporate access.
- **Consequences:** The Markdown in the sample is a hand-made stand-in, labeled as such, because the converter is not available locally (D-006). The dry run (T-020) cannot prove SC-2 against real converter output. Revisit if sanitized samples become available.
- **Scope:** Local development.

## D-011: Target the VS Code 1.108.2 feature set; no core dependency on Agent Skills

- **Date:** 2026-10-05
- **Status:** Proposed
- **Context:** The corporate runtime is VS Code 1.108.2 with Copilot Chat 0.36.2. The live VS Code docs describe 1.109+ fields and features (F-019). In 1.108.2, Agent Skills are experimental, off by default, and gated by account policy (F-017). Details are in [COPILOT_FORMATS.md](COPILOT_FORMATS.md).
- **Decision:** Corporate-facing artifacts use only mechanisms and frontmatter fields verified for 1.108.2: `.github/copilot-instructions.md`, `.github/instructions/*.instructions.md`, `.github/agents/*.agent.md`, and `.github/prompts/*.prompt.md`. No `user-invocable`, `disable-model-invocation`, `agents`, `hooks`, model arrays, or `mode`. Core workflows must not depend on Agent Skills. A skill may be added later as an optional extra if policy allows it.
- **Alternatives:** Follow the live docs (1.109+); build the analysis workflow as an Agent Skill now.
- **Consequences:** T-012..T-015 use the 1.108 field tables. Revisit when the corporate VS Code version changes; re-verify COPILOT_FORMATS.md then.
- **Scope:** Corporate runtime.

## D-012: Minimal tool set for the analysis agent

- **Date:** 2026-10-05
- **Status:** Proposed
- **Context:** All legacy tool ids are valid in 1.108.2 (F-006), but `vscode` adds side-effect tools, `agent` relies on experimental subagents, and the legacy prompt lacks `read` (F-016). The runtime has no internet or MCP.
- **Decision:** Use `tools: ['read', 'search', 'edit', 'todo']` for the analysis agent and the analysis prompt. Exclude `execute`, `vscode`, `web`, `agent`, and MCP tools. The agent body restricts edits to the analysis output location.
- **Alternatives:** Keep the legacy list; read-only (`read`, `search`) with output pasted by the user; add `agent` for subagents.
- **Consequences:** T-014 and T-015 use this list. `todo` is optional and can be dropped. Adding `agent` needs a new decision.
- **Scope:** Corporate runtime.

## D-013: Target architecture for the Copilot deliverables

- **Date:** 2026-10-05
- **Status:** Accepted (2026-10-05, approved by user; M-3 reached)
- **Context:** T-009. Copilot discovers files only in the 1.108 formats and only at a workspace-folder root (F-001, F-018). `applyTo` matches only attached files, and converted Markdown naming is Unknown (F-015, D-006). Agent Skills are gated (F-017, D-011). Deliverables must be self-contained in `agents-prompts/` (D-007). The tool set is `read, search, edit, todo` (D-012). The user confirmed on 2026-10-05 that agent mode and any custom agent are available. Full design: [ARCHITECTURE.md](ARCHITECTURE.md).
- **Decision:**
  - **Files.** `agents-prompts/.github/` contains:
    - `copilot-instructions.md`: global rules, always attached.
    - `instructions/traceability.instructions.md`: a runtime copy of the provenance standard, linked from the global file.
    - `instructions/analysis-output.instructions.md`: output location discovery, file selection, and templates.
    - Six domain checklists: `cobol`, `jcl`, `db2`, `vsam`, `cics`, `mq` `.instructions.md`.
    - One agent, `agents/cobol-analyst.agent.md`.
    - Three prompts: `analyze-change`, `document-program`, `revalidate-analysis`.

    A human user guide goes in `agents-prompts/README.md`.
  - **Critical rules always load.** They stay in `copilot-instructions.md`. Specialized rules load through explicit, content-marker routing in the agent body (relative links plus "read with readFile"), then the description listing, then opportunistic `applyTo` globs that are broad, documented, and adjustable.
  - **Frontmatter.**
    - `model` is not set anywhere.
    - Prompts set `agent: cobol-analyst` and repeat the D-012 tool list.
    - No 1.109+ fields, no Skills, no `AGENTS.md`, no `handoffs`.
  - **Outputs** go to a discovered location: the user's path, else an existing `analysis-index.md` set, else `analysis/<slug>/`. They are scaled to the task, with `analysis-index.md` as the only file that is always written.
  - **Workspace setup.** The corporate workspace is a multi-root workspace (the analysis folder plus `agents-prompts`). Copying `.github/` is the fallback.
  - **Legacy files** stay untouched until the user approves their removal. (Superseded in effect by D-014: removed 2026-10-05.)
- **Alternatives:**
  - (a) Put all rules in one large agent file: always loaded, which repeats the legacy context cost and mixes global and domain rules.
  - (b) Rely on `applyTo` for the domain rules: unreliable for read operations and unknown file names (F-015).
  - (c) Build the workflows as Agent Skills: off by default in 1.108 (D-011). Kept as a future optional enhancement.
  - (d) Keep the runtime traceability standard in `agents-prompts/docs/`: not discovered or listed by Copilot.
  - (e) Link to `COBOL_MD_TESTS/docs/TRACEABILITY.md`: not present at runtime (C-5).
  - (f) Keep the legacy fixed seven-file output: rejected by F-008.
  - (g) Copy `.github/` into each analysis workspace as the primary setup: the copies drift.
- **Consequences:**
  - T-012, T-013, T-014, T-015/T-016, and T-021 follow the work packages in [ARCHITECTURE.md](ARCHITECTURE.md#10-work-packages-for-implementation).
  - `docs/TRACEABILITY.md` stays the design master, and its runtime copy must be kept in sync (R-5). The TRACEABILITY.md intro needs a bookkeeping update to say so.
  - T-021's deliverable becomes `agents-prompts/README.md`.
  - The dry run (T-020) must check eager link resolution (R-1), multi-root instruction attachment (R-3), prompt-to-agent resolution (R-7), and checklist reading (R-8).
  - Preserve-list "proposed homes" are superseded by the ownership table in ARCHITECTURE.md section 6.
  - Revisit when the corporate VS Code version changes.
- **Scope:** Corporate runtime (deliverables); local development (work packages).
- **Implementation note (2026-10-05):** all files are implemented (T-012..T-016, T-021), and the simulated dry run (T-020) led to fixes F-020..F-029. Differences from the contract are recorded in [ARCHITECTURE.md](ARCHITECTURE.md) (section 3.3 `applyTo` values, the `analysis-output` budget overrun, section 4.5 output order, section 8 legacy line endings). The user approved this record on 2026-10-05 (M-3).

## D-014: Remove the legacy Copilot files after approval

- **Date:** 2026-10-05
- **Status:** Accepted (2026-10-05, approved by user)
- **Context:** `agents-prompts/agent cobol` and `agents-prompts/prompt project analysis` are not discovered by Copilot (F-001, F-002). All 22 preserve-list items now have an owning file in `agents-prompts/.github/` ([ARCHITECTURE.md section 6](ARCHITECTURE.md#6-preserve-list-ownership)). D-013 keeps the legacy files until the user approves removal. T-019 already normalized them to LF with identical content.
- **Decision:** Remove both legacy files from `agents-prompts/` once the user approves, in a separate commit that the user approves (D-007). Until then they stay in place, and the new files exclude them from input and output.
- **Alternatives:** Keep them permanently for history (git history already preserves them); move them to an `archive/` folder (still visible to developers and to `search`).
- **Consequences:** Less confusion for developers and no risk that the agent reads them as analysis input. `agents-prompts/README.md` section 11 and the exclusion rules in the agent and `analysis-output.instructions.md` would then need a small cleanup. Recommended only after the real dry run (T-023) confirms that the new files cover the legacy behavior.
- **Scope:** Corporate runtime.
- **Implementation note (2026-10-05):** the user approved removal before T-023. Both files were deleted in `agents-prompts` commit c718752 on `main`, pushed to `origin/main` by the user (T-026); their history remains in git, last present at 8b0c320. Legacy references were removed from the README, agent, prompts, `analysis-output.instructions.md`, and `.gitattributes`; the exclusion rules now exclude only `.github/` (T-025).

## D-015: Raw source is analyzed directly; only documents are converted

- **Date:** 2026-10-06
- **Status:** Accepted (2026-10-06, by user decision)
- **Context:** The user confirmed that the corporate practice is to analyze raw source as retrieved through Zowe Explorer (files with extensions, extensionless members, or Zowe Explorer workspace folders), and to convert only business documents to Markdown. The deliverables still described every source as converted to Markdown (F-031). [Source-to-Markdown Rules](../project_description.md#source-to-markdown-rules) assume that sources are converted.
- **Decision:** Raw source is the primary and authoritative input; it is never converted for analysis. A converted Markdown copy of a source is read only when no raw file exists, and then carries `Original not checked - To be confirmed`. The existing converter is used for documents only, which go into `documents/`. Citations default to `src:`; `md:` only when Markdown was read.
- **Override:** This is an exception to D-004 by explicit user decision: project_description.md is not edited, but its source-to-Markdown pipeline no longer applies to source code. It narrows D-006 to documents. It amends the D-013 `applyTo` rationale: patterns now target raw extensions and data-set-qualifier folders (for example `**/*.cobol/*`) first, with the converted-name forms kept as a fallback.
- **Alternatives:** Keep converting all sources (the earlier practice); support only Zowe workspace folders.
- **Consequences:** WP-A (T-027) updates `copilot-instructions.md`, the agent, `traceability.instructions.md`, [TRACEABILITY.md](TRACEABILITY.md), and the six checklists; `agents-prompts/README.md`, [SOURCE_RETRIEVAL.md](SOURCE_RETRIEVAL.md), and [WORKFLOW_GUIDE.md](WORKFLOW_GUIDE.md) describe raw source and documents-only conversion (T-030). The samples use `programs/` for raw source and keep the stand-in Markdown only as `_legacy-markdown/` (D-010 unchanged). SC-2 now concerns documents.
- **Scope:** Both.

## D-016: `/project-analysis` prompt and the flat project set

- **Date:** 2026-10-06
- **Status:** Accepted (2026-10-06, requested and approved by user)
- **Context:** The user asked for a prompt that analyzes a whole project from its documents and raw source and keeps the result up to date across analysis, development, and testing. D-013 allowed only index-scaled outputs and no fixed input folders (C-8).
- **Decision:** Add `.github/prompts/project-analysis.prompt.md` (tools per D-012, `agent: cobol-analyst`) and `.github/instructions/project-output.instructions.md` (no `applyTo`; linked from the two new prompts and from `analysis-output`). Discovery: `documents/` first (case-insensitive; fallback key-term search with a Non-blocking note), then local `programs/`, Zowe Explorer workspace folders, and other raw files, then earlier analyses. Output: a flat `analysis/` at the root of the workspace folder that holds `documents/` with `analysis-index.md` (`Set type: project`), `01_overview.md`..`06_open_questions.md`, `programs/<MEMBER>.md` and `jobs/<JOB>.md` for direct-impact artifacts, and optional `diagrams.md`. Re-runs update in place; IDs (`Q-`, `TSK-`, `ANO-`) are never renumbered or deleted. Code proposals are marked `Proposal - Not validated in the current environment.` and never edit sources.
- **Override:** Partially reverses D-013 for project mode only: a fixed input folder (`documents/`, with fallback) and a fixed file set are used, and `06_open_questions.md` replaces "open questions only in Required next". Other prompts keep D-013 behavior unless they find `Set type: project`. Prompts go from 3 to 5 (with D-017).
- **Alternatives:** Extend `/analyze-change`; a separate agent; a per-project subfolder by default (kept as the collision fallback `analysis/<project-slug>/`, R-11).
- **Consequences:** WP-B (T-028) and WP-C (T-029) build the files; [ARCHITECTURE.md](ARCHITECTURE.md) sections 3 and 5 updated; samples answer key section 5 (TC-1..TC-10).
- **Scope:** Corporate runtime.

## D-017: `/log-anomaly` prompt and `07_anomalies.md`

- **Date:** 2026-10-06
- **Status:** Accepted (2026-10-06, approved by user)
- **Context:** During testing, developers need to record anomalies against the project set and trace them to suspected code, tasks, and questions.
- **Decision:** Add `.github/prompts/log-anomaly.prompt.md`. It appends or updates `07_anomalies.md` (created on first use only) with `ANO-nnn` entries: reported facts as given, the suspected program and paragraph as Inference with a score, severity, status, and linked `TSK-`/`Q-` items. It reads suspected sources but never edits them, and never invents codes or log lines. It updates `05_progress.md` and the version history.
- **Alternatives:** Record anomalies in `04_tasks.md`; a separate defect tool.
- **Consequences:** Built in WP-C (T-029); samples gain `test-anomalies.md` and answer-key section 6.
- **Scope:** Corporate runtime.

## D-018: Zowe access path for source

- **Date:** 2026-10-06
- **Status:** Accepted (2026-10-06, approved by user)
- **Context:** Zowe Explorer offers two ways to give Copilot the source: a local download, or **Add to Workspace** (3.1.0 or later), which mounts a PDS as a virtual workspace folder with URI scheme `zowe-ds` (Confirmed, Zowe changelog and docs). Copilot `textSearch`/`fileSearch` over such a folder likely returns nothing or partial results, and `.github/` discovery and `applyTo` do not work inside it (Inference; known issue zowe-explorer-vscode#4520). The Zowe CLI needs an extra install.
- **Decision:** The primary path is a local download of members to `programs/` with Zowe Explorer **Download All Members...** (3.5.0 or later; untick Generate Directory Structure; set Override File Extension, for example `cbl`, `cpy`, `jcl`). Older versions: open the member and use **File > Save As**. `zowe-ds` folders are supported: the prompt enumerates with `listDirectory`, reads with `readFile`, lists the members actually read, marks search completeness Unknown, and adds a Non-blocking `Required next:` item to download locally (Blocking if a needed member could not be read). The Zowe CLI is not used.
- **Alternatives:** `zowe-ds` folders as the primary path; Zowe CLI download scripts.
- **Consequences:** Risk R-10 (zowe-ds search coverage) in [ARCHITECTURE.md](ARCHITECTURE.md#9-open-risks); checked in the corporate run (TC-11, T-023). Documented in `agents-prompts/README.md` section 5 and [SOURCE_RETRIEVAL.md](SOURCE_RETRIEVAL.md).
- **Scope:** Corporate runtime.

## D-019: Project-specific instruction files are context, not evidence

- **Date:** 2026-10-06
- **Status:** Accepted
- **Context:** The user guides (T-032) recommend a short `project-context.instructions.md` in the analysis folder's `.github/instructions/` (naming, libraries, glossary). The global rule "Never use `.github/` folders as input or output" did not distinguish evidence from context, so the agent could refuse to use such a file.
- **Decision:** `.github/` folders are never evidence or output: the agent does not search, cite, analyze, or write files in them. It follows instruction files there (including a project's `project-context.instructions.md`) as context; anything taken from them is Inference at most. Applied to the Scope rule of `copilot-instructions.md`, the agent's Inputs, and `agents-prompts/README.md` section 9 (a short project-context file is the one exception to the `applyTo: '**'` ban, see `guide/06-customization.md`).
- **Alternatives:** Keep the old rule and ask users to paste context into each request; allow citing project-context files as evidence.
- **Consequences:** Project context improves `Retrieve` hints and terminology without weakening the evidence model. Behavior in a real Copilot run is checked in T-023.
- **Scope:** Corporate runtime.
