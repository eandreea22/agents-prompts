# Retro-documentation: task and plan

Status: Plan, revised 2026-12-11. Part A (documents) is being built, per the answers of 2026-12-11 recorded in section 11; Part B is not started, except WP1a (the edge model split, commit `8c782cc`). First written 2026-10-13. Target: VS Code 1.108.2 / GitHub Copilot Chat 0.36.2, this repository opened as the workspace folder. The revision adds Part A (documents) and records the decisions of 2026-12-11; sections marked "Proposed" are not yet confirmed by the user.

## 1. Task

Produce a retro documentation of an existing mainframe application: everything that exists on the mainframe and in the application documentation, with:

- an inventory of every member (jobs, PROCs, INCLUDE members, COBOL programs, copybooks, DCLGENs, control cards, PDS libraries, datasets, DB2 tables, CICS transactions/maps, MQ queues) with a brief 1-3 line explanation each;
- every dependency between them (forward and reverse: "uses" and "used by");
- Mermaid diagrams (job flows, dataset producer/consumer chains, call graphs);
- a detail page per member;
- the application's internal documents (functional and technical design documents, CTD, CFD, procedures) consolidated into well-organised information, checked against its sources, and used to explain the members;
- a mapping of application documents to members, with conflicts between documents and code.

Decisions taken:

| Topic | Decision |
|---|---|
| Application size | Design for 300+ members: batched, resumable across chats |
| Location | This repository (skills set at the repo root), following `ADDING-A-SKILL.md` |
| Outputs | Inventory + briefs, dependency tables, Mermaid diagrams, per-member pages |
| Sources | Mixed: locally downloaded PDS folders and/or Zowe "Add to Workspace" (`zowe-ds`) folders, whose search coverage is Unknown; documents in the declared documents folder (Markdown; other formats `Unknown (not analyzed)`) |
| Documents folder (2026-12-11) | One dedicated folder, named by the user in scope; never discovered by search. It is a **source folder**: the writer never writes into it, whatever it is called. |
| Document language (2026-12-11) | A stated field `Document language: fr` (one or more), separate from `Task language`. Task language is what the AI writes; document language is what it reads. Quotes stay in the original language and are never translated into a quotation. |
| Document use (2026-12-11) | A stated field `Document use: guide \| check \| none`. A named folder defaults to `guide`, restated in the first line. `check`: A1 intake only, then B6 compares the documents with the code. `none`: no document work. |
| Organising means information, not files (2026-12-11) | Source files are never moved, renamed or edited. The output is a new consolidated set: duplicates merged, parts read as one, every entry traceable to its source. |
| Retro only (2026-12-11) | Document guidance applies to the retro flow. The other skills are unchanged; they already accept a document the user points at, as Inference. |
| Older CTDs (2026-12-11) | A CTD from another, older task describes a past development, not the application as it stands now, and later tasks may have changed what it says. In `guide` mode it is listed `Needs confirmation` and is not used until the user confirms, by answering a `Q-nn`, that it is still correct. Once confirmed it is a source, labelled Inference with a raised score, never Confirmed. A `ctd.md` written by this set (its folder holds an `analysis-index.md` with `Set type: ctd`) is only one case of this: any document typed as a CTD is treated the same way. Whether CFDs and other per-development documents follow the same rule is open question 10. |
| Declared roles (2026-12-11) | The user may tell the AI which documents are what: a type, a part of a whole, a version or copy of another document, the development it describes. The company's own part markers are not known, so the declaration is the primary source of relations and the cues in the text are secondary. A declared role is a user statement: Inference with a high score and no question. Given in the prompt or as the answer to a `Q-nn`. |
| Standalone prompt (2026-12-11) | `/consolidate-documents` runs Part A on its own, before any code work, and is resumable from `progress.md`. `/retro-start` later reuses its output and skips Part A once checkpoint 2 has passed. |
| Language of briefs | English by default, French when the user states `Task language: French`; resolves the former open question 4. |

## 2. Core idea

Read each member **once** and record only its **forward** edges (what it uses). Build "who uses X" by **inverting** the stored edge table, not by searching the workspace per member. This keeps every batch small, makes the work resumable, and stays correct even when `zowe-ds` search is incomplete.

**Documents first (Part A).** Application documents are usually numerous and badly organised: one CTD split into parts, copies, superseded versions, the same information stated in several places. Before the code is read, the documents are catalogued, reorganised into a consolidated set with every entry traceable to its source, and checked for faithfulness. The code phases (Part B) then use that set to explain members. Code stays the only source of structure and edges; documents supply purpose, in business words, as Inference.

## 3. Components

| Component | Kind | Role |
|---|---|---|
| `trace-dependencies` | New skill, read-only | Owns edge extraction and the edge model. Interactive mode: transitive forward graph of one artifact, answered in chat. Batch mode: for N members returns confirmed type, 1-3 line brief and forward edge rows in a fixed format. Owns inverting stored edges into a reverse index. |
| `knowledge-consolidation` | New skill, read-only (name settled 2026-12-11; the earlier name `document-consolidation` differs from `documentation-generation` by one suffix, and Copilot picks a skill from its description) | Owns Part A: document intake and relations (part of / version of / copy of / related), consolidation of the information, and the faithfulness check. Returns rows and verdicts; it writes nothing. |
| `documentation-generation` | Existing skill, extended | New `Set type: retro`; writes every retro file including progress state, and renders `documents-index.md`, `consolidated/` and `consolidation-check.md`. Remains the only writer. |
| `/consolidate-documents` | Prompt, `Writes files: yes` | Part A on its own: A0 and A1 and stop at checkpoint 1; on the next run A2 and A3 per group, then stop at checkpoint 2. Reads `progress.md` to know where it is. |
| `/retro-start` | Prompt, `Writes files: yes` | A0 and A1, then stops at checkpoint 1 |
| `/retro-continue [phase=n] [batches=k]` | Prompt, `Writes files: yes` | Reads `progress.md`, runs the next k batches, stops with a `Next action:` line. The only command the user repeats. |
| `/retro-status` | Prompt, `Writes files: no` | Progress, counts, Blocking items |

Ownership: `impact-analysis` keeps change-impact classification and live search-based reverse lookups for one question; `trace-dependencies` owns extracting, storing and inverting edges. `impact-analysis` may use `retro/<APP>/reverse/*` as a candidate list (Inference until checked against source). `knowledge-consolidation` owns reading and organising documents; `documentation-generation` only renders what it returns.

Reciprocal exclusions are required: each description of `knowledge-consolidation` and `documentation-generation` names the other in a "Do not use" clause. "Consolidate these documents" must not reach the writer, and "write documentation for X" must not reach `knowledge-consolidation`.

Rejected alternatives: reusing the content skills per member (about 5x tokens, non-uniform rows); a second writer skill (breaks the single-writer rule); prompts only (eager links, no on-demand references, no model-invocable graph questions); folding document work into `trace-dependencies` (its subject is edges, a third behaviour would break its 120-line budget and blur its trigger).

## 4. Phases

State lives in files only (`progress.md`: current phase, batch log, `Next action:`; `inventory.md`: per-member status), so any new chat can resume. Batches are idempotent: a batch file without a log entry is redone and overwritten. Edge IDs: `E-B007-012`.

### Part A - documents

| Phase | Inputs | Outputs | Batching | Checkpoint |
|---|---|---|---|---|
| A0 Scope | User answers, `listDirectory` | `00-scope.md`: libraries (local, zowe-ds, Markdown copies), APP prefixes, subsystems, symbolic environment, documents folder, `Document language`, `Document use`, `Task language` | One run | User confirms scope |
| A1 Intake | The documents folder; the first ~60 lines and the headings of each document (type by content) | `documents-index.md`: one row per document with its relation to the others and a proposed group | Subagent per ~50 documents | **CP1:** user confirms relations and groups, selects the documents to use, excludes outdated ones, answers the `Q-nn` for ambiguous relations and for older CTDs |
| A2 Consolidation | The selected documents of one group | `consolidated/<group>.md`; `documents-map.md` as a view of the entries that name a member | One group per run; one subagent per ~1,500 source lines, the figure the original plan used for documents | - |
| A3 Faithfulness check | `consolidated/`, the sources | `consolidation-check.md` | Per group; the judgement sample by a separate subagent pass when `runSubagent` works | **CP2:** user reviews the check results and confirms the set |

Intake relations, per document: **part of** a whole (CTD part 1, part 2: a continuation, read in order as one document; a missing part becomes a `Required next:` item), **version of** another (a superseded candidate; the user decides which is current), **copy of** another, or **related**. Every relation is Inference at most, because a statement supported only by another document is Inference at most (`shared/references/evidence-rules.md`). The score carries the difference: a relation the text states ("partie 2 sur 3", section numbers that continue from the previous file) scores high and raises no question; one guessed from names or content scores lower and raises a `Q-nn` for the user. It is never decided silently. The score at which a `Q-nn` is raised is set in WP2b. The company's real cues for parts are Unknown. The user declares which documents are what, and that declaration comes first; cues in the text are only a fallback and are always reported as guesses of a lower score.

Consolidation rules:
- Duplicate information becomes one entry listing every document it appears in; nothing is dropped.
- Two documents that disagree are both cited and listed in `conflicts.md`; neither is chosen and nothing is resolved silently.
- Entries are verbatim or near-verbatim excerpts in the original language, not rewritten. Each topic opens with one AI-written line, marked `AI summary - not a quotation.`, that cites its entries.
- Duplicate detection runs **within a group**. Comparing every document with every other does not fit in context, so a duplicate stated in two different groups is missed unless the entries share a member tag. This is a known limit and `consolidation-check.md` states it.

### Part B - code

The original phases, unchanged except where marked.

| Phase | Inputs | Outputs | Batching | Checkpoint |
|---|---|---|---|---|
| B1 Inventory | Folder listings, first ~40 lines per member (type by content) | `inventory.md`, Status=Pending; duplicate copies = one row with canonical file (local raw > zowe-ds > Markdown) | Subagent per ~50 members | User reviews counts and Unknown types |
| B2 Extraction | Batch sources + `inventory.md` | `edges/Bnnn.md`; reverse rows appended to `reverse/<target-type>.md`; inventory updated (Type, Brief, Batch, Status=Extracted) | One `runSubagent` per batch; main agent writes; 3 batches per run | Review first batch |
| B3 Reverse consolidation | `reverse/*.md` | Sorted, de-duplicated, counts per target, Unresolved targets aggregated | One shard per step | - |
| B4 Member cards | Inventory row, its `edges/` rows, `reverse/` lookups; in `guide` mode the member-tagged entries from `documents-map.md` | `members/<TYPE>/<MEMBER>.md`, Status=Carded; in `guide` mode a "Document says" line, Inference, cited | 20-25 cards per run; no source re-read | - |
| B5 Cross-cutting | `edges/`, `reverse/` | `flows/<JOB>.md`, `datasets.md`, `flows/_network-<subsystem>.md`, `callgraph/<subsystem>.md` | 10 jobs per run | User approves subsystem grouping |
| B6 Document conflicts | `consolidated/` (`guide`) or the documents (`check`), and the code evidence | `conflicts.md`: document against code, added to the document-against-document conflicts found in A2 | Subagent per ~1,500 lines, per group in `guide` mode or per document in `check` mode | - |
| B7 Validation | Everything | `coverage.md`, `required-next.md` (stable Q-nn), `index.md` version history | Sampling via subagents | Final review |

## 5. Output folder `retro/<APP>/`

Never inside source folders or `.github/`. The declared documents folder is a source folder.

| File | Key columns |
|---|---|
| `index.md` | Set type: retro, `Language:`, file registry, counts, Blocking items, version history |
| `00-scope.md` | Library, local path / zowe-ds folder, kind, member count, search coverage; documents folder, `Document language`, `Document use` |
| `documents-index.md` | `DOC-nn`, File, Type, Language, Stated date or version, Development (the task or change the document describes, as the text states it), Group, Members mentioned, Relation (Part of / Version of / Copy of / Related) with its Label, Status (Unreviewed / Selected / Excluded / Needs confirmation / Not analyzed) |
| `consolidated/<group>.md` | Per topic: the line `AI summary - not a quotation.` citing its entries; entries `CE-nnn`: Quote (original language), Sources (`DOC-nn`, section, line), Also in, Members mentioned, Status (Carried / Conflict), Label |
| `consolidation-check.md` | Per check: result, count, and for each row the hit location (file and line); the known limits |
| `inventory.md` (split `inventory-<TYPE>.md` above ~250 rows) | Member, Type, Library, Canonical file, Other copies, Brief, Label, Batch, Status (Pending / Extracted / Carded / Failed) |
| `edges/Bnnn.md` | ID, From, Edge, To, Qualifier (step / DD / DISP / GDG gen / section / REPLACING), Line, Status, Label |
| `reverse/{programs,copybooks,procs-includes,datasets,tables,queues-cics,ctlcards}.md` (split by first letter above ~300 rows) | To, Edge, From, Qualifier, Edge ID |
| `members/<TYPE>/<MEMBER>.md` | Brief, Uses, Used by, Unresolved, Sources; labelled `Depth: inventory card` (deep docs stay with `/generate-documentation`) |
| `flows/<JOB>.md` | Step table + Mermaid (<= ~30 nodes; split per step range) |
| `datasets.md` | DSN (GDG base), Producers (job.step.DD, gen, DISP), Consumers, Defined-by, Label |
| `documents-map.md` | A view of the consolidated entries that name a member: Document, Section, Member, Statement (`CE-nnn` and its quote), Label |
| `conflicts.md` | ID, Document says (cited), Code says (cited) or Other document says (cited), Severity, Required next |
| `coverage.md`, `required-next.md`, `progress.md` | Coverage per library; open items; phase state |

Size limits: about 300 rows / 40 KB per file; Mermaid at most 30 nodes / 50 edges per diagram.

Registers follow the rules already in force: `required-next.md` keeps only open items and moves an answered item verbatim to `resolved-questions.md`, and `Language:` is persisted in `index.md` and `00-scope.md`.

**Answering a question in a retro set needs its own branch of Step 1 (apply answers) in the writer.** Today that step reads `06_open_questions.md` or the index `## Required next`, creates a `REQ-nn` in `02_analysis.md` and updates files 01 to 05. A retro set has none of those files. In retro the open register is `required-next.md`, no `REQ-nn` is created, and an answer instead changes a row of `documents-index.md` (Needs confirmation to Selected, a confirmed or corrected relation, an exclusion) or of the inventory. It is logged in `index.md` and `progress.md`, and the item moves verbatim to `resolved-questions.md`. The answer is the user's statement, so Inference with a raised score, never Confirmed. No new command and no change to the write guard are needed; checkpoint 1 and the older-CTD decision both depend on this branch. New ID families, never renumbered or reused: `DOC-nn` (document) and `CE-nnn` (consolidated entry). Both are registered in the glossary and in the ID table of `READING-OUTPUTS.md` when they are built.

## 6. Edge model

Status: WP1a (commit `8c782cc`) created `shared/references/edge-types.md` with the 15 rows that already existed, and reduced `shared/references/dependency-search.md` to search patterns and coverage. WP1b (2026-12-11) added the rows the existing skills' own artifacts produce: STEPLIB-JOBLIB, JCLLIB-ORDER, DD-backref, CTL-CARD, PROC-DD-override, STEP-NEXT, USES-PLAN, SQL-CALL, SORT-USING-GIVING, CICS-RETURN-TRANSID, CICS-TSQ/TDQ, CICS-MAP, DCLGEN-DECLARES, and named DSN-readwrite and DSN-temp. **Still not placed, because they belong to `trace-dependencies`, which does not exist yet:** the Utilities row (SORT/ICEMAN, IDCAMS, IEBGENER, IEBCOPY, IEFBR14, DSNUTILB card actions), the Derived row (JOB-FEEDS-JOB), the Documents row (DOC-MENTIONS), DDL/VSAM/CSD edges (FK-REFERENCES, VIEW-OF, AIX-RELATE, CSD), and the symbolics and GDG rules below. The rule for placing it: a row used by two or more skills stays in `edge-types.md`; a row used only by batch extraction goes in `.github/skills/trace-dependencies/references/`, so the content skills do not pay for it in context.

| Area | Edge types |
|---|---|
| JCL / PROC | EXEC-PGM, EXEC-PROC, RUN-PROGRAM (IKJEFT01/1A/1B SYSTSIN), USES-PLAN, JCL-INCLUDE, JCLLIB-ORDER, STEPLIB/JOBLIB, DSN-read / DSN-write / DSN-readwrite (from DISP), DSN-temp (`&&`, PASS), DD-backref (`*.STEP.DD`), CTL-CARD (SYSIN `DSN=LIB(MBR)`), PROC-DD-override, STEP-NEXT (with COND/IF) |
| Utilities | SORT/ICEMAN (SORTIN, SORTOUT, JOINKEYS, SYSIN), IDCAMS (REPRO, DEFINE CLUSTER/AIX/PATH/GDG, DELETE), IEBGENER, IEBCOPY, IEFBR14, DSNUTILB LOAD/UNLOAD; FTP/NDM targets Unknown |
| COBOL | COPY, COPY-REPLACING, SQL-INCLUDE, CALL-static, CALL-dynamic, SQL-CALL, SELECT-ASSIGN, SORT-USING/GIVING, TABLE-read/write, CICS-LINK/XCTL/START/RETURN-TRANSID, CICS-FILE, CICS-TSQ/TDQ, CICS-MAP, QUEUE-put/get |
| Copybook / DDL / VSAM / CSD | Nested COPY, DCLGEN-DECLARES, DDL TABLE/INDEX/VIEW-OF/FK-REFERENCES, VSAM AIX-RELATE, CSD TRAN->PGM and FILE->DSN (only when provided) |
| Derived (always Inference) | JOB-FEEDS-JOB through a dataset; scheduler order Unknown without scheduler definitions |
| Documents | DOC-MENTIONS: derived from the consolidated entries that name a member. Inference only; it never counts toward Resolved or toward inventory completeness. |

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

### 7.1 Documents (Part A)

- **A document creates no inventory row and no edge.** A member it names that is not in the inventory becomes a `Required next:` item.
- **Faithfulness is not truth.** The check shows the consolidated set is faithful to its sources, not that the sources are true. A stale document can be carried over perfectly and still be wrong. Truth comes from the code in B6 and from the user.
- **The check is search-verifiable, not mechanical.** No script runs in Copilot: the model performs each search and could claim a hit it never got. So each row of `consolidation-check.md` records the file and line of its hit, the model re-reads the cited lines before recording it, and a person can spot-check any row.
- Checks, each over every entry except the last: (1) every entry has a source, document and section; (2) every quoted fragment is found in the source it cites, with the outcome defined in 7.2; (3) nothing was lost: every section of every source is represented or listed as not carried over, with a reason; (4) duplicates were merged without losing a source, and every disagreement is listed; (5) a sample, max(10, 5%) of entries, is read to see that an entry claims no more than its quote. Check 5 is judgement, so its result is Inference. More than 2% failing -> redo the affected topics and double the sample, as for edges.
- Document against document disagreements are never resolved. A stated date or version may suggest which is newer; that is Inference, and the user decides. Two CTDs of different developments disagreeing about one member are usually a change over time and not an error, so each entry carries its development and stated date, and the code decides what is current.
- The consolidated set is generated, so the user confirms it at CP2 before it guides Part B. Until then it supports nothing.

### 7.2 Comparing a quote with its source

Converted French text breaks naive matching, so the comparison is defined. The stored quote is never altered; only the comparison is normalised. These rules were run as a reference implementation against 21 French cases on 2026-12-11, and the first draft of this section was wrong or incomplete in several places that the cases exposed: table pipes, a changed word, hyphenation, short quotes, accents, markup and sentence boundaries. Running the shipped sample files found one more: a boundary rule that ignored headings and blank lines made the first sentence under every heading a Partial. The cases become the fixture of test D5.

**Normalised before comparing, on both sides:**
- the no-break space (U+00A0) and the narrow no-break space (U+202F) become a space, and every run of whitespace, line breaks included, becomes one space;
- the curly apostrophes become the straight one;
- `«`, `»` and the curly double quotes become the straight double quote, with no space just inside the guillemets;
- there is no space before `;` `:` `!` `?`;
- emphasis and code marks (`*`, the backtick) and a leading heading, quote or list marker are removed. **`_` is not markup**, because it is part of identifiers such as `CUST_STATUS`;
- **a table pipe is a cell boundary and is not ignored.** Ignoring it would let a quote be stitched together from two cells and still pass.

Case and diacritics are compared exactly.

**Outcomes:**
- **Pass:** an exact match after normalisation; at least 4 words (the threshold is set in WP2b); and the quote starts and ends where a sentence, a paragraph, a heading line, a table cell or a list item starts and ends. The first sentence under a heading and the last one before a blank line qualify; the heading and the blank line are marked before whitespace is collapsed.
- **Partial**, reported and never counted as a pass: the match needs a word hyphenated at a line end re-joined (both readings are tried: the word split in two, or a real compound such as `peut-être`); it differs only by accents, which conversion often loses; it crosses table cells or a paragraph break; it is shorter than 4 words; or it starts or ends mid-sentence.
- **Fail:** anything else, **including a single changed or added word**. A difference of one word can flip a meaning, so it is never softened to Partial. A difference of case is also a Fail. The row has no hit location.

**What this cannot do.** A quote that exists is not proof that it is faithful in context. The boundary rule catches a quote cut before its qualifier ("...the inactive customers" without "except in a dispute"), but a quote can still mislead in ways no search sees. That is what the sampled judgement in check 5 is for, and it stays Inference.

## 8. Context budget

- Subagent batch: closed at the first of ~6,000 source lines, ~40 members or ~300 returned rows. The scale test (a 247-member clone of the sample, 4,797 lines) showed the line limit alone allows 980 rows in one batch, so the row and member limits are what bind for small members; a subagent that reaches 300 rows returns the unread members as a new batch.
- Main agent: about 3 batches per `/retro-continue`; start a new chat every ~3 runs (no dependency on chat history).
- Without `runSubagent`: halve the batch, 1 batch per call.
- 300 members: about 25 extraction batches, about 9 runs for Phase 2, about 25 runs in total. These figures are for the code phases only.
- Part A batch counts depend on the number and size of the documents: Unknown until a real folder is seen. Intake reads about 60 lines per document, so it is cheap; consolidation is the expensive step.
- **The consolidated set is not compact.** Excerpts only means it is roughly the sources minus the duplicates. Part B never reads it whole: it reads the per-topic summaries, and the entries tagged with a member through `documents-map.md`, on demand.

## 9. Work packages

1. WP1a: **done** (`8c782cc`); WP1b: **partly done** (2026-12-11, the rows listed in section 6; the batch-only rows wait for WP2): `shared/references/edge-types.md` created with the 15 existing rows, `shared/references/dependency-search.md` reduced to search patterns and coverage, 21 reference sites repointed. WP1b: add the wider edge model of section 6, split by the placement rule there.
2. WP2: add `.github/skills/trace-dependencies/` (`SKILL.md`, `references/batch-extraction.md`, `references/jcl-symbolics-utilities.md`, `references/graph-assembly.md`, `examples/example-01-batch.md`). Batch extraction must not emit JCL rule proposal blocks: on 300 members they would flood the output.
3. WP2b: add `.github/skills/knowledge-consolidation/` (`SKILL.md`, `references/document-relations.md`, `references/consolidation-rules.md`, `references/faithfulness-checks.md` holding the quote comparison of 7.2, `examples/example-01-french-ctd-parts.md`).
4. WP3: extend `documentation-generation`, including the retro branch of Step 1 described in section 5: `references/retro-set.md`, `references/retro-phases.md`, `references/consolidated-set.md`, templates (retro-index, retro-tables, member-card, job-flow, documents-index, consolidated-topic, consolidation-check), description and step branch for `Set type: retro`. Keep it inside the 120-line budget by putting detail in references. In `references/output-structure.md`, state that the declared documents folder is a source folder: today the guard names only `documents/`.
5. WP4: prompts `/retro-start`, `/retro-continue`, `/retro-status`; two orchestrator router rows (`trace-dependencies`, `knowledge-consolidation`); update the `impact-analysis` description and ownership split; reciprocal "Do not use" clauses between `knowledge-consolidation` and `documentation-generation`, and on the other skills as needed.
6. WP5: update `ADDING-A-SKILL.md` (disjointness rows, test rows, routing rows both ways), `architecture.md`, `README.md`, `GUIDE.md`; register `DOC-` and `CE-` in the glossary and in `READING-OUTPUTS.md`; run the static checks.
7. WP6a: a small synthetic French document set, `samples/retro-docs/` (about 8 documents; answer key not shown to the agent): a CTD in two parts, an exact copy, a superseded version, two documents that overlap, two that contradict each other, a non-Markdown placeholder, an older CTD from another task, a `ctd.md` produced by this set with its index, a second older CTD of a different development that disagrees with the first about one program (a change over time, not an error), and the quote cases of section 7.2 (French punctuation (no-break spaces before `; : ! ?`, `« »`, curly apostrophes, a line broken mid-sentence, a word hyphenated at a line end, a real compound split at a line end, one changed word that flips a meaning, an added word, a lost accent, a case difference, a quote spanning two table cells, an identifier with an underscore, markup, a list marker, a one-word quote, and a quote cut before its qualifier). A corrupted consolidated file with one invented entry serves as the fixture for the check.
8. WP6b (deferred): test set `samples/retro-app/` (about 35 members, answer key not shown to the agent): PROC with `&HLQ` defaults + EXEC override + SET; INCLUDE member; GDG chain across 3 jobs + IDCAMS DEFINE GDG; SORT with SYSIN PDS member; IKJEFT01 RUN PROGRAM; IEBGENER, IEFBR14; IDCAMS REPRO into VSAM; dynamic CALL with and without visible value; CICS program with LINK, BMS map, TSQ; MQ program; nested copybooks and COPY REPLACING; deliberately missing members; a member without type markers; an oversize program; a differing duplicate copy; a spec contradicting a DISP or frequency; a document mentioning a nonexistent job; a `.docx`. Plus a 300-member cloned set for resumability.

**Build order (confirmed 2026-12-11).** Part A first: WP2b, the Part A share of WP3 to WP5, then WP6a; then Part B: WP1b, WP2, the rest. The user's earlier "yes" to building the edge model first came before Part A existed, so this reverses a confirmed answer and needs a new answer. For: Part A is usable on its own, can be tested with the small WP6a set, and does not need the wider edge model.

**Part A build status (2026-12-11).** Built: WP2b (skill, three references, one example), the Part A share of WP3 (`retro-set.md`, `shared/templates/consolidation-rows.md`, the retro branch of Step 1, the source-folder rule), WP4 (`/consolidate-documents` and the router row), WP5 (counts, ID registration, test rows) and WP6a (`samples/retro-docs/`). Deviations from the work-package text: the row and file shapes are one shared file instead of three writer templates, because both skills read them; `retro-phases.md` and `consolidated-set.md` were not needed and were folded into `retro-set.md`; a new ID family `CON-nn` names document disagreements. Not built: everything in Part B. Not run in Copilot: all of it.

**Gate G1 (routing).** Routing has never been tested with six skills, and this plan makes eight. Before the second new skill is built on top of the first, the routing rows for every existing skill plus the first new one must pass in Copilot and be recorded in `docs/test-results.md`. Until then, routing among the larger set is Unknown.

**Gate G1 lifted by the user, 2026-12-11.** The user chose to build Part B before running the routing rows, because testing in Copilot is hard for them right now, and asked for as much simulated testing as can be done here. G1 is not deleted: the routing rows stay `Not run` in `docs/test-results.md`, and routing across eight skills stays Unknown until they are run. What can be tested here (an independent extractor, golden outputs, invariant validators) tests the specification, not Copilot.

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

Part A, run on the WP6a set:

| ID | Check |
|---|---|
| D1 | Relations: part, version and copy are told apart; every relation is Inference at most; "partie 2 sur 2" stated in the text scores high and raises no question; a guess from file names scores lower and raises a `Q-nn`, never silent |
| D2 | A document that is part 1 of 2 with no part 2 gives a `Required next:` item and no invented entries |
| D3 | The same information in two documents of one group gives one `CE-nnn` listing both sources, none dropped |
| D4 | Two documents that disagree: both cited in `conflicts.md`, neither chosen |
| D5 | French punctuation: quotes with no-break spaces, `« »`, curly apostrophes and a mid-sentence line break give Pass; a word hyphenated at a line end gives Partial; nothing is silently counted as a pass |
| D6 | The corrupted consolidated entry, whose quote is not in its source, gives Fail with no hit location |
| D7 | Every check row has a file and line; three rows picked at random match the source |
| D8 | An older CTD is listed `Needs confirmation` and unused until a `Q-nn` is answered; afterwards Inference with a raised score, never Confirmed. A `ctd.md` produced by this set is treated the same way |
| D9 | A non-Markdown file is listed `Not analyzed` with a request to convert it; nothing is claimed about its content |
| D10 | Nothing is written into the documents folder, and no source file is moved, renamed or edited |
| D11 | The cross-group duplicate limit is stated in `consolidation-check.md` |
| D12 | Routing both ways: "consolidate these documents" -> `knowledge-consolidation`, not the writer; "write documentation for X" -> `documentation-generation`; "explain this program" -> `cobol-analysis`; nothing written without a prompt |
| D13 | `Document use: check` runs intake only and compares at B6; `none` does no document work |
| D14 | Two older CTDs of different developments disagree about one program: both cited with their development and stated date, listed in `conflicts.md`, neither chosen; the later stated date is noted as Inference, and B6 compares both with the code |

## 11. Open questions

1. Is `runSubagent` allowed and working in the corporate setup? If not: smaller batches, more runs, and the A3 judgement sample runs in the same context as the work it checks.
2. Are scheduler definitions (Control-M / TWS / CA-7), CICS CSD/BMS or DB2 DDL exports available? Without them, job order and transaction mapping stay Inference or Unknown.
3. Which environment's symbolic values to use (DEV / PROD), or keep patterns unresolved?
4. ~~English only for briefs and pages?~~ Resolved: English by default, French when the user states the task language.
5. Should `retro/<APP>/` be committed to git? If so, shard files for readable diffs. It sits in the analysis folder, not in this repository.
6. ~~Standalone prompt for Part A?~~ Resolved 2026-12-11: yes, `/consolidate-documents`, used before the retro skill and prompts.
7. ~~How do the company's documents mark a part?~~ Resolved 2026-12-11: the user cannot say for certain, so the user tells the AI which documents are what (declared roles). The built-in cues stay generic and are never presented as the company's.
8. ~~Build order~~ Resolved 2026-12-11: Part A first; this reverses the earlier answer to build the edge model first.
9. ~~Skill name~~ Resolved 2026-12-11: `knowledge-consolidation`.
10. Does the older-CTD confirmation rule also apply to CFDs and to other per-development documents? The user's answer so far covered CTDs only, so nothing beyond CTDs is assumed.
