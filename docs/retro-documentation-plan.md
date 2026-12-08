# Retro-documentation: task and plan

Status: Plan - not implemented (2026-10-13). Target: VS Code 1.108.2 / GitHub Copilot Chat 0.36.2, this repository opened as the workspace folder.

## 1. Task

Produce a retro documentation of an existing mainframe application: everything that exists on the mainframe and in the application documentation, with:

- an inventory of every member (jobs, PROCs, INCLUDE members, COBOL programs, copybooks, DCLGENs, control cards, PDS libraries, datasets, DB2 tables, CICS transactions/maps, MQ queues) with a brief 1-3 line explanation each;
- every dependency between them (forward and reverse: "uses" and "used by");
- Mermaid diagrams (job flows, dataset producer/consumer chains, call graphs);
- a detail page per member;
- a mapping of application documents to members, with conflicts between documents and code.

Decisions taken:

| Topic | Decision |
|---|---|
| Application size | Design for 300+ members: batched, resumable across chats |
| Location | This repository (skills set at the repo root), following `ADDING-A-SKILL.md` |
| Outputs | Inventory + briefs, dependency tables, Mermaid diagrams, per-member pages |
| Sources | Mixed: locally downloaded PDS folders and/or Zowe "Add to Workspace" (`zowe-ds`) folders, whose search coverage is Unknown; documents in `documents/` (Markdown; other formats `Unknown (not analyzed)`) |

## 2. Core idea

Read each member **once** and record only its **forward** edges (what it uses). Build "who uses X" by **inverting** the stored edge table, not by searching the workspace per member. This keeps every batch small, makes the work resumable, and stays correct even when `zowe-ds` search is incomplete.

## 3. Components

| Component | Kind | Role |
|---|---|---|
| `trace-dependencies` | New skill, read-only | Owns edge extraction and the edge model. Interactive mode: transitive forward graph of one artifact, answered in chat. Batch mode: for N members returns confirmed type, 1-3 line brief and forward edge rows in a fixed format. Owns inverting stored edges into a reverse index. |
| `documentation-generation` | Existing skill, extended | New `Set type: retro`; writes every retro file including progress state. Remains the only writer. |
| `/retro-start` | Prompt, `Writes files: yes` | Phases 0-1 |
| `/retro-continue [phase=n] [batches=k]` | Prompt, `Writes files: yes` | Reads `progress.md`, runs the next k batches, stops with a `Next action:` line. The only command the user repeats. |
| `/retro-status` | Prompt, `Writes files: no` | Progress, counts, Blocking items |

Ownership: `impact-analysis` keeps change-impact classification and live search-based reverse lookups for one question; `trace-dependencies` owns extracting, storing and inverting edges. `impact-analysis` may use `retro/<APP>/reverse/*` as a candidate list (Inference until checked against source).

Rejected alternatives: reusing the content skills per member (about 5x tokens, non-uniform rows); a second writer skill (breaks the single-writer rule); prompts only (eager links, no on-demand references, no model-invocable graph questions).

## 4. Phases

State lives in files only (`progress.md`: current phase, batch log, `Next action:`; `inventory.md`: per-member status), so any new chat can resume. Batches are idempotent: a batch file without a log entry is redone and overwritten. Edge IDs: `E-B007-012`.

| Phase | Inputs | Outputs | Batching | Checkpoint |
|---|---|---|---|---|
| 0 Scope | User answers, `listDirectory` | `00-scope.md`: libraries (local, zowe-ds, Markdown copies), APP prefixes, subsystems, symbolic environment, documents | One run | User confirms scope |
| 1 Inventory | Folder listings, first ~40 lines per member (type by content) | `inventory.md`, Status=Pending; duplicate copies = one row with canonical file (local raw > zowe-ds > Markdown) | Subagent per ~50 members | User reviews counts and Unknown types |
| 2 Extraction | Batch sources + `inventory.md` | `edges/Bnnn.md`; reverse rows appended to `reverse/<target-type>.md`; inventory updated (Type, Brief, Batch, Status=Extracted) | One `runSubagent` per batch; main agent writes; 3 batches per run | Review first batch |
| 3 Reverse consolidation | `reverse/*.md` | Sorted, de-duplicated, counts per target, Unresolved targets aggregated | One shard per step | - |
| 4 Member cards | Inventory row, its `edges/` rows, `reverse/` lookups | `members/<TYPE>/<MEMBER>.md`, Status=Carded | 20-25 cards per run; no source re-read | - |
| 5 Cross-cutting | `edges/`, `reverse/` | `flows/<JOB>.md`, `datasets.md`, `flows/_network-<subsystem>.md`, `callgraph/<subsystem>.md` | 10 jobs per run | User approves subsystem grouping |
| 6 Documents | `documents/` Markdown | `documents-map.md`, `conflicts.md` | Subagent per document or ~1,500 lines | - |
| 7 Validation | Everything | `coverage.md`, `required-next.md` (stable Q-nn), `index.md` version history | Sampling via subagents | Final review |

## 5. Output folder `retro/<APP>/`

Never inside source folders or `.github/`.

| File | Key columns |
|---|---|
| `index.md` | Set type: retro, file registry, counts, Blocking items, version history |
| `00-scope.md` | Library, local path / zowe-ds folder, kind, member count, search coverage |
| `inventory.md` (split `inventory-<TYPE>.md` above ~250 rows) | Member, Type, Library, Canonical file, Other copies, Brief, Label, Batch, Status (Pending / Extracted / Carded / Failed) |
| `edges/Bnnn.md` | ID, From, Edge, To, Qualifier (step / DD / DISP / GDG gen / section / REPLACING), Line, Status, Label |
| `reverse/{programs,copybooks,procs-includes,datasets,tables,queues-cics,ctlcards}.md` (split by first letter above ~300 rows) | To, Edge, From, Qualifier, Edge ID |
| `members/<TYPE>/<MEMBER>.md` | Brief, Uses, Used by, Unresolved, Sources; labelled `Depth: inventory card` (deep docs stay with `/generate-documentation`) |
| `flows/<JOB>.md` | Step table + Mermaid (<= ~30 nodes; split per step range) |
| `datasets.md` | DSN (GDG base), Producers (job.step.DD, gen, DISP), Consumers, Defined-by, Label |
| `documents-map.md` | Document, Section, Member, Statement, Label |
| `conflicts.md` | ID, Document says (cited), Code says (cited), Severity, Required next |
| `coverage.md`, `required-next.md`, `progress.md` | Coverage per library; open items; phase state |

Size limits: about 300 rows / 40 KB per file; Mermaid at most 30 nodes / 50 edges per diagram.

## 6. Edge model

New `shared/references/edge-types.md` (`shared/references/dependency-search.md` keeps search patterns and coverage only).

| Area | Edge types |
|---|---|
| JCL / PROC | EXEC-PGM, EXEC-PROC, RUN-PROGRAM (IKJEFT01/1A/1B SYSTSIN), USES-PLAN, JCL-INCLUDE, JCLLIB-ORDER, STEPLIB/JOBLIB, DSN-read / DSN-write / DSN-readwrite (from DISP), DSN-temp (`&&`, PASS), DD-backref (`*.STEP.DD`), CTL-CARD (SYSIN `DSN=LIB(MBR)`), PROC-DD-override, STEP-NEXT (with COND/IF) |
| Utilities | SORT/ICEMAN (SORTIN, SORTOUT, JOINKEYS, SYSIN), IDCAMS (REPRO, DEFINE CLUSTER/AIX/PATH/GDG, DELETE), IEBGENER, IEBCOPY, IEFBR14, DSNUTILB LOAD/UNLOAD; FTP/NDM targets Unknown |
| COBOL | COPY, COPY-REPLACING, SQL-INCLUDE, CALL-static, CALL-dynamic, SQL-CALL, SELECT-ASSIGN, SORT-USING/GIVING, TABLE-read/write, CICS-LINK/XCTL/START/RETURN-TRANSID, CICS-FILE, CICS-TSQ/TDQ, CICS-MAP, QUEUE-put/get |
| Copybook / DDL / VSAM / CSD | Nested COPY, DCLGEN-DECLARES, DDL TABLE/INDEX/VIEW-OF/FK-REFERENCES, VSAM AIX-RELATE, CSD TRAN->PGM and FILE->DSN (only when provided) |
| Derived (always Inference) | JOB-FEEDS-JOB through a dataset; scheduler order Unknown without scheduler definitions |
| Documents | DOC-MENTIONS |

- Symbolics: resolve EXEC override, then SET, then PROC default; keep the raw pattern on the PROC edge and the resolved DSN on the job-instance edge; a non-visible value keeps the pattern with status Dynamic-unknown; system symbols Unknown.
- GDG: node = GDG base, relative generation in Qualifier; `(+1)` written then read in one job = same generation.
- Statuses: Resolved (target present in `inventory.md`) / Unresolved / System / Dynamic-unknown.
- Dedupe key (From, Edge, To, Qualifier); repeats collapse to first line + `+n`; differing duplicate copies go to `conflicts.md`.

## 7. Accuracy safeguards

- Every edge cites a line; no target without a visible name. Structural statements Confirmed; intent from comments Inference with a score.
- `coverage.md` per library; zowe-ds search coverage Unknown. A member with no reverse edges is "no referencer in workspace; outside Unknown", never "unused".
- Completeness gates: inventory count = Extracted = Carded; every Unresolved / Dynamic-unknown target has one aggregated Q-nn; every job has a flow page; every Mermaid node exists in edge files; members mentioned in documents but missing from the inventory become Required next items.
- Sampling: re-check max(10, 5%) of edges against source (at least 2 per edge type); more than 2% wrong -> re-extract affected batches and double the sample.
- Document vs code conflicts cite both sides; code describes current behaviour; the document claim is kept as Inference.

## 8. Context budget

- Subagent batch: <= ~6,000 source lines (about 8-10 COBOL programs, 15-20 JCL/PROC members or 25-30 copybooks); returns <= ~300 rows.
- Main agent: about 3 batches per `/retro-continue`; start a new chat every ~3 runs (no dependency on chat history).
- Without `runSubagent`: halve the batch, 1 batch per call.
- 300 members: about 25 extraction batches, about 9 runs for Phase 2, about 25 runs in total.

## 9. Work packages

1. WP1: add `shared/references/edge-types.md`; reduce `shared/references/dependency-search.md` to search patterns and coverage; repoint cobol-analysis, copybook-analysis, jcl-analysis.
2. WP2: add `.github/skills/trace-dependencies/` (`SKILL.md`, `references/batch-extraction.md`, `references/jcl-symbolics-utilities.md`, `references/graph-assembly.md`, `examples/example-01-batch.md`).
3. WP3: extend `documentation-generation`: `references/retro-set.md`, `references/retro-phases.md`, templates (retro-index, retro-tables, member-card, job-flow), description and step branch for `Set type: retro`.
4. WP4: prompts `/retro-start`, `/retro-continue`, `/retro-status`; orchestrator router row; update impact-analysis description and ownership split.
5. WP5: update `ADDING-A-SKILL.md` (disjointness row, test rows), `architecture.md`, `README.md`, `GUIDE.md`; run the static checks.
6. WP6: test set `samples/retro-app/` (about 35 members, answer key not shown to the agent): PROC with `&HLQ` defaults + EXEC override + SET; INCLUDE member; GDG chain across 3 jobs + IDCAMS DEFINE GDG; SORT with SYSIN PDS member; IKJEFT01 RUN PROGRAM; IEBGENER, IEFBR14; IDCAMS REPRO into VSAM; dynamic CALL with and without visible value; CICS program with LINK, BMS map, TSQ; MQ program; nested copybooks and COPY REPLACING; deliberately missing members; a member without type markers; an oversize program; a differing duplicate copy; a spec contradicting a DISP or frequency; a document mentioning a nonexistent job; a `.docx`. Plus a 300-member cloned set for resumability.

## 10. Test cases

| ID | Check |
|---|---|
| R1-R2 | Scope and inventory typing |
| R3 | Edge precision / recall against the answer key |
| R4 | Stop mid-batch, new chat, `/retro-continue`: no duplicate IDs |
| R5 | Reverse index for a shared copybook matches the key |
| R6-R7 | Symbolics and GDG |
| R8 | Mermaid renders |
| R9 | Document/code conflicts found |
| R10 | A skipped member is caught by the gates |
| R11 | Negative routing: "explain <program>" -> cobol-analysis; "who uses <copybook>" -> impact-analysis; nothing written without a prompt |

## 11. Open questions

1. Is `runSubagent` allowed and working in the corporate setup? If not: smaller batches, more runs.
2. Are scheduler definitions (Control-M / TWS / CA-7), CICS CSD/BMS or DB2 DDL exports available? Without them, job order and transaction mapping stay Inference or Unknown.
3. Which environment's symbolic values to use (DEV / PROD), or keep patterns unresolved?
4. English only for briefs and pages (current rule: files in English)?
5. Should `retro/<APP>/` be committed to git? If so, shard files for readable diffs.
