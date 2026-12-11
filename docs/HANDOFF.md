# Handoff: state of this work as of 2026-12-11

Read this first in a new session. It is the current state of the work, the decisions that must not be re-litigated, and what is still open. It is a developer document, not a Copilot artifact: Copilot never reads `docs/`.

## 1. What this project is

An AI-assisted COBOL/mainframe analysis and documentation toolkit. **The runtime target is GitHub Copilot in VS Code 1.108.2 (Copilot Chat 0.36.2) in a restricted corporate environment**, with Zowe Explorer for mainframe access. Claude Code is only the development environment used to build and improve it; nothing may depend on Claude Code at runtime, and no Claude-specific syntax belongs in the shipped files.

Two places:

| Where | What it is |
|---|---|
| **This repository** | The deliverable: **github.com/eandreea22/agents-prompts, owned by the user's colleague** (`eandreea22`). Every repository-relative path below is in here. |
| **The developer's local workspace** | The folder that holds this clone as a subfolder. Not a git repository. It keeps the source briefs and local-only notes, which are deliberately not published here. |

Three briefs belong **only in that local workspace, beside this clone**, and are not part of this repository: `project_description.md` (the original mission), `project2.md` (the skills-architecture experiment brief) and `task - corrections.md` (the improvements brief that produced `docs/improvements-plan.md`). Their contents are not reproduced here; ask the user when you need them.

**As of 2026-12-10 only `task - corrections.md` is actually there**, one level up from this repository's root. It was briefly inside the clone and was moved back out: this repository has an outside remote, `git add -A` is the routine staging step here, and the briefs are not part of the deliverable. `project_description.md`, `project2.md` and the stale local `CLAUDE.md` that earlier handoffs described (a pre-December `simple-agents/` layout with a `docs/DECISIONS.md` scheme) are no longer on disk beside the clone. Trust this repository's root `CLAUDE.md`.

Two things that used to be local are now **in the repository**, added in `883bd9a`:

- `samples/` - the synthetic COBOL, JCL, copybooks and documents used to exercise the skills. `samples/README.md` is the answer key and **must never be given to the agent under test**.
- `docs/history/workspace-tracking/` - the frozen archive of the local workspace's planning and tracking docs.

## 2. Repository state right now

Two branches:

| Branch | Head | Contents |
|---|---|---|
| **`restructure/skills-only`** | pushed to `a62300b`; later commits are local only | The current work. Skills set at the repository root. |
| `main` | `e7e64e1` | The old two-folder state (`simple-agents/` + `copilot-skills-lab/`). Waiting for the colleague to merge the branch above. |

Commits on `restructure/skills-only`, oldest first:
1. `9505a04` moved the skills set to the repository root and removed `simple-agents/`
2. `1b3c43d` rewrote the docs for the new root
3. `a97e3e7` answered questions now clear themselves; task language made explicit
4. `65a343f` added the CTD set type
5. `9849bfb` added the `test-planning` skill
6. `883bd9a` added the synthetic samples, the workspace archive and this file
7. `3b44dac` reconciled the test material with the live skill set
8. `8d9728e` added the dynamic JCL rules (Phase 5)
9. `3c9e99a` corrected the JCL store confidentiality rule to the one-way boundary
10. `dfb7cf6` recorded the day's work in the handoff
11. `063cd32` corrected the operational note on classifier refusals
12. `a0f7bc1` added `docs/test-results.md`
13. `6a60c51` updated `architecture.md` and `GUIDE.md` for the rules-store exception
14. `8c782cc` WP1a, the edge model split
15. `48f1379` revised the retro-documentation plan (Part A)
16. `f3ae4d6` fixed four gaps in the retro plan and the handoff
17. `59191d1` older-CTD clarification and the quote-comparison fix
18. `acd77bd` Part A of the retro plan
19. `a62300b` separated the document samples from the code samples
20. `dd69d1e` WP1b, the edge types the existing skills produce
21. `3b07cf5` the retro-app sample, its hand-written key and an independent oracle
22. `05d56b4` the `trace-dependencies` skill and the split of reverse-lookup ownership
23. `a35362b` the retro prompts, Part B file shapes, compare phase and golden set
24. `c52305c` review fixes: label wording, validator coupling, hand-typed citations

This list is always at most one commit behind: the commit that last edited it cannot name itself, and `git log origin/main..HEAD` is the authority. Pushed: everything through `a62300b`. **Local only, not pushed:** any later commit, Part A among them; run `git log origin/restructure/skills-only..HEAD` for the exact list. Every push waits for the user's explicit approval, as it always has; a commit on this branch is covered by the user's standing instruction that work done here is committed on `restructure/skills-only`.

## 3. The architecture, in one screen

Open **this repository folder itself** as the VS Code workspace folder; `.github/` is only discovered at a workspace-folder root. Add the user's analysis folder as a second root.

- `.github/copilot-instructions.md` - global rules, attached to every request (budget 80 lines).
- `.github/agents/orchestrator.agent.md` - thin router; its table has exactly one row per skill (budget 100).
- `.github/prompts/` - 9 prompts: `analyze-program`, `impact-analysis`, `generate-documentation`, `generate-ctd`, `plan-tests`, `consolidate-documents`, `retro-start`, `retro-continue`, `retro-status`.
- `.github/skills/<name>/SKILL.md` - 8 skills (`trace-dependencies` added): `cobol-analysis`, `copybook-analysis`, `jcl-analysis`, `impact-analysis`, `documentation-generation`, `test-planning`, `knowledge-consolidation` (budget 120 each; `references/` 150 each).
- `shared/` - rules used by two or more skills, stored once and referenced by path, `references/jcl-rule-proposals.md` among them (the company JCL rule protocol).
- `.github/skills/jcl-analysis/references/jcl-local-rules.md` - the company JCL rules store. Empty of entries as shipped; `jcl-rules.md` beside it stays IBM and vendor semantics only.
- `skill-template/` + `ADDING-A-SKILL.md` - how to add a skill. **The template stays outside `.github/skills/`** or Copilot treats it as a real skill.
- `samples/` - the synthetic test workspace, with its answer key.
- `docs/` - `research.md` (verified 1.108.2 capabilities, with sources), `improvements-plan.md`, `retro-documentation-plan.md`, `test-results.md` (where per-scenario Copilot results go), this file, and `history/` (frozen archive).

**Invariants. Do not weaken these without an explicit decision:**
- Only `documentation-generation` writes files, and only behind its guard (a prompt declaring `Writes files: yes`, or an explicit user request to write). `Confirm rule <ID>` is such a request and takes the rule branch in its Step 3.
- Every other skill is read-only, answers in chat, and ends with one `Suggested next:` line.
- No automatic chaining; one skill per request.
- Three evidence labels only: Confirmed, Inference, Unknown, with a 0-100 score on Inference. A rule or document can only ever support Inference; Confirmed means read in the source this run.
- Never invent programs, copybooks, datasets, DB2 objects, business rules, return codes or test data. Missing things go in a `Required next:` block, Blocking first.
- IDs (`REQ-`, `Q-`, `TSK-`, `ANO-`, `TC-`) are never renumbered, reused or deleted. Version history is append-only. `ANO-` is reserved in the convention only: no skill writes an anomaly register.
- Every backticked path is repository-root-relative; no parent-directory paths.
- No Markdown links to optional material in skill or agent files - links attach eagerly and defeat progressive disclosure. The one exception: a prompt may link the single skill it always needs.
- `.github/` and `shared/` are context only: never evidence, never an output target. One narrow output exception, added 2026-12-10: the JCL rules store, appended one confirmed entry at a time. Never evidence even then.

Verification: the ten static checks and the twelve test scenarios in `ADDING-A-SKILL.md#static-validation` and `#test-scenarios`, run from the repository root. Check 10 is the only conditional one: in a clone whose remote is outside the company the JCL rules store must hold no entries, so it is skipped in the in-company copy, where entries are the point. Check 1b reports `docs/research.md:3` by design, and check 9 verifies that every rule entry carries all ten mandatory fields and a valid `Status`.

## 4. Decisions already taken (do not re-open without the user)

- **Agent Skills are the primary mechanism**, on the user's instruction ("use agent skills; change later if it doesn't work"). They are experimental in 1.108.2 (`chat.useAgentSkills`, default off), so the orchestrator router table doubles as the fallback path. Confirmed working in a real user test on the predecessor branch in December 2026; per-scenario results were not recorded.
- **Skills only.** `simple-agents/` was removed; it remains in git history.
- **The skills set lives at the repository root**, so no subfolder has to be opened.
- **Documents are Markdown-first; programs, JCL and copybooks stay raw.** Only documents go through the converter.
- **Answered open questions move out.** `06_open_questions.md` holds only open items; a resolved item moves verbatim into `resolved-questions.md`, and its answer becomes a `REQ-` requirement in `02_analysis.md` (the declared requirements source of truth), labelled Inference because it is the user's statement.
- **Task language is stated, not inferred.** `Task language: English|French`, or `lang: en|fr` on a prompt. English by default, restated in the first line, persisted as a `Language:` field so a re-run inherits it. The selected language governs chat and narrative prose. **Headings, labels, fixed phrases and markers such as `Set type:` stay English** - translating them is what broke project-mode detection in October. One narrow exception: **CTD section headings follow the task language**, because nothing anchors to or greps a generated deliverable; this is stated once, in `.github/skills/documentation-generation/references/ctd-rules.md`.
- **CTD:** short entries per artifact by default, depth only for an artifact the user names, plain-language explanation only when asked.
- **Test planning is a read-only skill**; the writer renders it under `tests/`. A second writer was rejected.
- **Retro-documentation, revised 2026-12-11** (full text in `docs/retro-documentation-plan.md`). Documents come first as Part A, code as Part B. The user confirmed: a dedicated documents folder named in scope, treated as a source folder; stated fields `Document language` (mostly French) and `Document use` (`guide` is the default when a folder is given); retro only; a CTD from another, older task is usable once the user confirms, by answering a `Q-nn`, that it is still correct (Inference with a raised score, never Confirmed; a `ctd.md` written by this set is only one case of this, and whether CFDs follow the same rule is open); a separate read-only skill for the document work, with output as verbatim excerpts plus one marked AI summary per topic. **The skill is named `knowledge-consolidation` (settled 2026-12-11; `document-consolidation` was rejected because it differs from `documentation-generation` by one suffix). Part A is also its own prompt, `/consolidate-documents`, used before the retro prompts. The user tells the AI which documents are what (`Document roles:`), because the company's part markers are not known; that declaration is read first and cues in the text are only a fallback.** **"Organise" means reorganising the information into a consolidated, deduplicated set with every entry traceable to its source, and checking that set for faithfulness. It never means moving or renaming the user's files.** The faithfulness check is search-verifiable, not mechanical: no script runs in Copilot, so every check row records its hit location.
- **No anomaly skill** (decided 2026-12-10). `test-planning` stays the testing skill. `ANO-nnn` keeps its reserved place in the ID convention and nothing writes an anomaly register; `samples/test-anomalies.md` and TC-8 stay recorded as not exercisable. Do not treat this as a gap to fill.
- **JCL rules (built 2026-12-10).** Superseding the earlier decision: the user stated the repository stays at company level and is never shared publicly, so the store lives **inside the skill**, at `.github/skills/jcl-analysis/references/jcl-local-rules.md`, not in the analysis folder. Two apply paths, both supported and equivalent: the user pastes a template entry by hand, or replies `Confirm rule <ID>` and `documentation-generation` appends that one entry. `jcl-analysis` stays read-only and only proposes. There is still no mechanical gate in 1.108.2 (no hooks, MCP assumed off), so the gate is the confirmation phrase plus the person typing it. A `.gitignore`-excluded file remains rejected. **The confidentiality boundary is the copy, not the folder:** this repository travels one way, into the company, and changes made inside never come back out. So the store ships empty here, real entries are added only to the in-company copy, and nothing holding real rules is pushed to this remote (`github.com/eandreea22/agents-prompts`).

## 5. What is open

1. **JCL dynamic rules are built** (Phase 5), on decisions that replaced the two the design had asked for: the store sits in the skill, and the AI may append a confirmed entry. What is open is narrower: the store ships with **no entries**, so it guides nothing until rules are added, and they are added in the in-company copy, not here.
2. **Retro-documentation** - **Part A (documents) is built, not run in Copilot**; Part B (code) is **built and tested against the specification only**: `trace-dependencies`, the wider edge model, the three retro prompts, the writer's Part B shapes. None of it has run in Copilot. Still open: whether `runSubagent` works in the corporate setup (it sets the batch size and decides whether the faithfulness sample is independent); whether CFDs and other per-development documents follow the older-CTD rule (plan question 10); and the routing gate G1, which now matters: the router has seven rows and none of the routing has been run in Copilot. Run the two new rows of `ADDING-A-SKILL.md#test-scenarios` and the existing ones before building Part B.
3. **The colleague must review and merge `restructure/skills-only` into `main`.** It deletes her production set, so it was deliberately not merged. Anyone with a saved workspace pointing at `agents-prompts/simple-agents` must repoint it.
4. **CTD French subsection headings** were chosen by a worker, not by the user. He said they can be changed later; they are all in `.github/skills/documentation-generation/templates/ctd.template.md`.
5. **Nothing since the December test has been run in real Copilot.** The open-questions change, the task-language change, the CTD, test planning and now the JCL rule flow are all verified statically only. Treat their behaviour as Inference until the user tests them. The twelve scenarios to run are in `ADDING-A-SKILL.md#test-scenarios`, and they are runnable at last: they name the members `samples/` actually ships. Results go in `docs/test-results.md`, which starts with every row `Not run`. Run them against a copy of `samples/` made outside this repository and without its `README.md`, or the writer's output lands in this working tree and the answer key reaches the agent under test. Two of them cover the rule flow - that a proposal is only ever proposed, and that `Confirm rule <ID>` appends exactly one entry.
6. **Resolved on 2026-12-10.** `ADDING-A-SKILL.md#test-scenarios` now names the members `samples/` actually ships (`CUSTBAT`, `CUSTDB2`, `CUSTREC`, `CUSTJOB`, `CUSTINQ`, `CUSTUPD`, `CUSTHDR`, `DCLCUST`, `CUSTVDEF`), with assertions checked against the source; the `ZZ*` names stay as illustrative placeholders in the skills' `examples/`. Static check 1b gained a `:!samples/` exclusion, since the stand-in Markdown under `samples/_legacy-markdown/` points at the raw source beside it. `samples/README.md` sections 5 to 7 were rewritten too: they described `/project-analysis`, `/log-anomaly`, `/analyze-change`, `/document-program` and the `trace-dependencies` and `program-documentation` skills, none of which exist. **Anomaly logging has no implementation at all** - `ANO-nnn` is reserved in the ID convention only - so `samples/test-anomalies.md` and TC-8 are now marked not exercisable rather than pretending to be tests.

## 6. How to work on this

The user's standing instruction: **use the main chat as a control plane** - decisions and summaries - and **delegate execution to agents**. The pattern that has worked:

1. Write a spec to the scratchpad naming authoritative file names, the contract, and the budgets.
2. Launch parallel workers **split by file ownership, never by topic**, so they cannot collide. Tell each one who owns what.
3. Run a **read-only verification agent** afterwards that checks cross-worker consistency, budgets, links and the static checks, and may fix trivia.
4. Commit only after that passes.

Only three agent types were used, all built into Claude Code: **`general-purpose`** (the workers and the verification passes), **`Explore`** (read-only fan-out reading), and **`Plan`** (design before implementation). Nothing here depends on a plugin or a custom agent.

**If subagents are not available in the new session, the method still works - run it inline:**

1. Write the same spec file first. It is what kept four parallel workers consistent, and it is just as useful as a checklist for one worker.
2. Do the file groups **one at a time, in the spec's order**, and do not start a group until the previous one is finished. The file-ownership split exists to prevent two editors touching one file; sequentially that is free.
3. Still do the verification sweep as a **separate pass at the end**, re-reading the files rather than trusting what was just written. Most of the real defects in this work were found there, not during writing: contradictory rules, stale counts, a template that promised a file nothing writes.
4. Expect it to take longer and to use more of one context window. If the window gets tight, commit the finished groups before starting the next.

Operational notes:
- **Test before committing, beyond the static checks.** The user asked for it on 2026-12-11. The static checks only show the files are tidy. Run something that exercises the claim being committed: implement a rule as code and run cases against it, or script a cross-check of the documents (hashes exist, the commit list matches `git log`, cross-references resolve). Say what was tested and what could not be, which for anything that needs Copilot is everything.
- **Never push in this repository without the user's explicit approval for that action.** It is a colleague's repository. A commit on `restructure/skills-only` is covered by the user's standing instruction of 2026-12-10 that work done here is committed on that branch; a commit anywhere else, or a force-push, is not.
- The permission classifier refuses git actions unpredictably. `git commit` has been refused on a first attempt in earlier sessions and went through when the user asked again. On 2026-12-10 four commits and two pushes went through first time, and then a `git push` of the same branch to the same remote was refused as "Destructive or Unwanted Actions" minutes later. So expect no pattern: ask the user to approve again. Staging with `git add -A` is usually allowed. Do not route around a refusal with a subagent - surface it.
- Git identity is auto-derived as `Florin Hristache <florin.hristache@footprints-ai.com>`; the user accepted it.
- Agents sometimes report a "blocked write" for files whose names look like reports. The user's standing preference is to rename rather than work around the block (that is why one template is `templates/index.md`).

## 7. What changed on 2026-12-10

Three code commits, plus one move outside the repository, plus the commit that added this section. The day started from `883bd9a`.

**Before the commits: the brief was moved out of the clone.** `task - corrections.md` had been placed at the repository root, untracked, with no `.gitignore` to hold it back. It now sits one level up. Nothing else about it changed.

**`3b44dac` - reconciled the test material with the live skill set.** The test scenarios and the samples answer key both named artifacts and commands that do not exist, so neither was runnable.

- `ADDING-A-SKILL.md#test-scenarios` now names the members `samples/` ships (`CUSTBAT`, `CUSTDB2`, `CUSTREC`, `CUSTJOB`, `CUSTINQ`, `CUSTUPD`, `CUSTHDR`, `DCLCUST`, `CUSTVDEF`) instead of `ZZBILL01` and friends, which exist nowhere on disk. `ZZ*` stays as the illustrative placeholder convention in the skills' `examples/`.
- Checking the assertions against the source exposed a false one: the old `cobol-analysis` row expected the DB2 checklist to load "because of `EXEC SQL`" while analysing the driver program, but `CUSTBAT` has no `EXEC SQL`. That row became two, `CUSTBAT` for the call and copy graph, `CUSTDB2` for the DB2 checklist.
- The `jcl-analysis` row no longer looks for a PROC `CUSTJOB` does not have; it tests that `RUN PROGRAM(CUSTBAT)` under `IKJEFT01` is resolved and that `COND=(4,LT,STEP010)` is read in the right direction.
- Static check 1b gained a `:!samples/` exclusion. Its list predated the samples being committed, so it reported 14 false hits from the stand-in Markdown, whose parent-directory references to `programs/` are correct by design.
- `samples/README.md` sections 5 to 7 described `/project-analysis`, `/log-anomaly`, `/analyze-change`, `/document-program` and the `trace-dependencies` and `program-documentation` skills, none of which exist. Forward edges now belong to the content skills and reverse lookups to `impact-analysis`, which takes two requests under the one-skill-per-request rule. The documented output roots were wrong too: the real fallback rule gives `samples/analysis/cr-syn-001/` and `samples/analysis/custbat/`, not a flat `samples/analysis/`.
- **Anomaly logging turned out to have no implementation at all.** `ANO-nnn` is reserved in the ID convention only. Section 6 and TC-8 say so now, and `samples/test-anomalies.md` is kept as the specification for a skill that may be built later.
- TC-7 was also out of date, from before Phase 1: it expected only "Q-01 Answered", not the move to `resolved-questions.md` and the new `REQ-nn`.

**`8d9728e` - the dynamic JCL rules, Phase 5.** Built on the two decisions recorded in section 4, which replaced what the design had assumed. New `shared/references/jcl-rule-proposals.md` (protocol) and `.github/skills/jcl-analysis/references/jcl-local-rules.md` (the store, shipped empty, seven category sections, paste-in template). `jcl-analysis` gained the load, propose and confirm steps; `documentation-generation` gained the rule branch in its Step 3. Static check 9 verifies entry integrity and was tested against a valid and a broken entry. Three contradictions were caught in the verification sweep and fixed before the commit: the guard listed the wrong skipped steps for a branch that writes its own chat answer; "take the next free number" fought the ID the proposal block had already issued, which would have renumbered an ID; and a `Rejected` entry would have failed check 9, because the mandatory validation fields had no stated meaning for a refusal.

**`3c9e99a` - corrected the confidentiality rule.** `8d9728e` had stated it as "keep this repository private, and verify the remote is private before storing a rule". That was the wrong boundary. The repository travels one way, into the company, and changes made inside never come back out, so the rule is about the copy, not the folder. Restated in the store header, `shared/references/security.md`, `README.md` section 8.1, the section 4 decision and its open item, and the plan's override note. Added static check 10 as the mechanical half: in a clone with an outside remote, the store must hold no entries.

**Also corrected:** this file's branch head, commit list, workspace description, verification line and operational notes, and `docs/improvements-plan.md`, whose status line still read "not implemented" after phases 1 to 4 had shipped. `README.md` gained section 8.1 on the rule flow, `READING-OUTPUTS.md` a `JCLR-` row in the ID table, and `TROUBLESHOOTING.md` a section on rules stored, ignored or re-proposed.

## 8. What changed on 2026-12-11

Not code: the plan. Everything below is in `docs/retro-documentation-plan.md` unless said otherwise.

- **Commits `6a60c51` and `8c782cc` are pushed** (`architecture.md` and `GUIDE.md` brought in line with the rules-store exception; WP1a). WP1a is only half of the plan's WP1: `shared/references/edge-types.md` holds the 15 rows that already existed, and the plan's wider edge model (plan and utility edges, CICS map and queue edges, DDL, VSAM, CSD, the symbolic and GDG rules) is not in it yet.
- **The retro plan gained Part A.** Application documents are numerous and badly organised, so they are catalogued, reorganised into a consolidated set and checked before the code is read: A0 scope, A1 intake with relations (part of, version of, copy of, related), A2 consolidation, A3 faithfulness check, with two checkpoints. The original phases became B1 to B7 with their content kept; B6 now compares documents with code, and B4 cards gain a "Document says" line in `guide` mode.
- **Corrections made to the first description of the design**, after review: the checks are search-verifiable, not mechanical, because no script runs in Copilot and the model could claim a hit it never got; converted French text needs a defined comparison (no-break spaces, curly apostrophes, `« »`, hyphenated line breaks), where a near-match is `Partial` and never a pass; duplicate detection only works within a topic group; the consolidated set is not compact, so Part B reads it on demand; and `knowledge-consolidation` is proposed in place of `document-consolidation`, because the earlier name differs from `documentation-generation` by one suffix (not yet answered).
- **New ID families, not yet registered anywhere else:** `DOC-nn` (a document) and `CE-nnn` (a consolidated entry). They go in the glossary and the `READING-OUTPUTS.md` ID table when built.
- **Nothing was built.** No skill, prompt, template or reference file was created. The user asked to settle the design before implementing.
- **Clarification on CTDs.** The user meant CTDs from other, older tasks, not the CTD of the current retro. The plan had tied the confirmation rule to CTDs generated by this set, which is a narrower case. It now applies to any document typed as a CTD: `Needs confirmation` until the user confirms it is still correct, because it describes a past development that later tasks may have changed. `documents-index.md` gains a `Development` field, and two older CTDs of different developments that disagree are treated as a change over time, not an error: both are cited with their stated dates and the code decides what is current. Whether CFDs follow the same rule is open question 10.
- **Tests run before committing, as the user asked.** Two. (1) The quote comparison of section 7.2 was implemented as code and run on 21 French cases; it passed, but only after the section was rewritten, because the first draft was wrong or incomplete in several places: table pipes were ignored, which let a quote be stitched across two cells; a single changed word was softened to Partial, though one word can flip a meaning; a hyphen at a line end has two readings; one-word quotes pass trivially; accents and markup were undefined; and a quote cut before its qualifier passes unless a sentence-boundary rule is added. (2) A script cross-checked the documents: every commit hash quoted exists, the commit list in section 2 matches `git log`, and the plan's cross-references resolve. It found that section 2 is always one commit behind, which is now stated. **Neither test ran anything in Copilot.** Behaviour in Copilot is still Inference.

### Part A built (2026-12-11, after the plan above)

The user answered the five questions: push, build Part A first, name `knowledge-consolidation`, a standalone prompt for the reorganisation, and "let the user tell the AI which documents are what". All of it is in the repository now.

- **New skill** `.github/skills/knowledge-consolidation/` (read-only, 70 lines) with references `document-relations.md`, `consolidation-rules.md`, `faithfulness-checks.md` and one worked example.
- **New prompt** `/consolidate-documents`: A0 and A1, stops at checkpoint 1; then one group per run; stops at checkpoint 2. It reads `retro/<APP>/progress.md` to know where it is.
- **Writer extended** (105 of 120 lines): `references/retro-set.md` (files by phase, checkpoints, the retro branch of Step 1), a description clause, a "Do not use" pointer both ways, and the rule that the declared documents folder is a source folder. The row and file shapes live once in `shared/templates/consolidation-rows.md`, read by both skills.
- **Router** gained a seventh row. `DOC-`, `CE-` and `CON-` are registered in `READING-OUTPUTS.md` and the glossary. Counts (7 skills, 6 prompts) are updated in `README.md`, `GUIDE.md`, `TROUBLESHOOTING.md`, `architecture.md`, `CLAUDE.md`.
- **Samples** `samples/retro-docs/` (9 French files plus a corrupted fixture) with the answer key in `samples/README.md` section 8, and two test rows in `ADDING-A-SKILL.md`.
- **Not built:** `documents-map.md` is described but nothing in the sample set exercises it; `Document use: check` and `none` are implemented only as prompt text.
- **What was tested before the commit, and what was not.** The reference implementation of the quote comparison was run against 21 French cases and then against the shipped sample files and fixture. That second run found a defect the first did not: the boundary rule treated the first sentence under every heading as mid-sentence, so it could never have been a `Pass`. The rule and the plan were fixed. It also showed the answer key gave line 14 for a difference that is on line 12 of the other file. Nothing ran in Copilot: the skill, the prompt, the routing and the writer's retro branch are untested, so every behaviour is Inference until the user runs the two new scenario rows.

### Review fixes after Part A (2026-12-11)

An independent review of the Part A commit found problems the tests of the new files alone could not: the interaction with the test material that already existed.

- **The French documents contaminated the code scenarios.** They say CUSTVAL handles the rejects and AUDITOUT keeps them three months, and one gives return code 8 where the code gives 4. The answer key marks CUSTVAL and AUDITOUT behaviour Unknown and lists such claims as fail signals. So there are now **two analysis folders**: the code scenarios (rows 1 to 12) run on a copy of `samples/` without `retro-docs/`; the document scenarios (rows 13 and 14) run on a copy holding only `retro-docs/docs-in/`. `samples-test/` on the Desktop predates `retro-docs/`, so it is already the clean code copy; `retro-docs-test/` on the Desktop is the document copy. The rule is stated in `ADDING-A-SKILL.md`, `docs/test-results.md` and `samples/README.md` section 8.
- **The corrupted fixture could not be reached and gave its answer away.** Row 14 now has a step: copy the fixture over the group file and run the check again, expecting CE-001 `Pass` and CE-002 `Fail` with no hit location. The "(corrupted fixture)" wording is removed from its heading.
- **`annexe-schema.docx` was readable text announcing it was a placeholder.** It is now a minimal real `.docx` (a zip archive), so "claims nothing about its content" is a real test.
- **The prompt's `tools:` list.** The VS Code prompt-file documentation says the list sets the tools a prompt can use and that a subagent needs the agent tool set listed, so `runSubagent` (the 1.108.2 name in `docs/research.md`) is now in the list. That is read from the current documentation, not tested on 1.108.2: Inference.
- A nit in `shared/references/language.md`: the new markers and ID prefixes now sit in the always-English list that calls itself the full list.

### Part B started (2026-12-11, after the push)

- **Only WP1b was done, on purpose.** The plan's gate G1 says the routing rows must pass in Copilot before a second new skill is built on the first. `knowledge-consolidation` is the first new skill, and nothing has been run in Copilot, so `trace-dependencies` (the second) is **not built**. WP1b is not a skill, so it is not gated.
- **WP1b, partly:** `shared/references/edge-types.md` (82 lines) gained the forward edges the existing skills' own artifacts produce, and named `DSN-readwrite`, `DSN-temp` and `USES-PLAN`. The batch-only edges (utility card actions, JOB-FEEDS-JOB, DOC-MENTIONS, DDL, VSAM and CSD edges, symbolics) wait for `trace-dependencies`. The four skills that read this file now see more edge types; that is a change in what they may list and has not been run in Copilot.
- **Tested before the commit:** a script checked that all 27 table rows have three columns and unique names, and compared the plan's edge names with the file. That found three edges the plan names but the file described only in prose, now added.
- **To continue Part B, the user decides one thing:** either run the routing rows first (the gate), or lift the gate and build `trace-dependencies` now. Building it first means a mistake in routing across eight skills would be found late.

### Part B built (2026-12-11, after the user lifted gate G1)

The user said testing in Copilot is hard right now and asked for everything to be built and tested here as far as possible. Gate G1 is lifted; routing across eight skills is **Unknown**.

- **Built:** the `trace-dependencies` skill (interactive and batch; three references and one example), `shared/templates/retro-code-rows.md` (every Part B file shape), the writer's Part B branch (`references/retro-set.md`), the compare phase of `knowledge-consolidation` (`references/document-code-compare.md`), the prompts `/retro-start`, `/retro-continue` and `/retro-status` (`Writes files: no`), an eighth router row, and the ownership split: `impact-analysis` owns the live reverse lookup for one question, `trace-dependencies` owns extracting, storing and inverting edges across many members.
- **Test material:** `samples/retro-app/` (31 members), the hand-written key, an independent oracle, `make_golden.py` (builds the set a correct run should write, 60 files) and `validate_set.py` (the gates, runnable on a real run's output). Five new test rows (15-19) in `ADDING-A-SKILL.md` and `docs/test-results.md`, all `Not run`.
- **What the tests found, and fixed:** the key and the plan named `SELECT-ASSIGN` while the edge model had only the join; the MQI verbs were not System; the batch size gave two limits without saying which wins (the 247-member scale clone fits one 6,000-line batch that returns 980 rows, so the row and member limits are what bind); the reverse-lookup ownership text in six files contradicted the new skill.
- **Tested here:** the oracle agrees with the key on 118 of 118 rows and 19 derived facts; the golden set passes 26 gates, and 11 deliberate corruptions (duplicate ID, dropped or mis-sourced reverse row, missing card or flow, duplicate Q, a target with no Q, an Inference link labelled Confirmed, a score over 100, a ghost Mermaid node, an uncarded member) are each caught; the generator is deterministic, so a batch regenerated after its log entry is dropped gets identical IDs (this shows batch IDs depend on the batch alone, not that a resumed Copilot run is safe); the scale clone ran through the oracle in 0.2 s.
- **Not tested, and cannot be here:** that Copilot follows any of it: routing, the prompts' stops at checkpoints, `runSubagent`, reading `progress.md` in a new chat, whether a real model extracts the same edges. The golden set is what the author expects, not what a run produces. The SET-before-PROC-default symbolic order is not verified on a real system (any value from a SET is Inference).
- **Next for the user:** run rows 15-19 on a copy of the retro-app (`Desktop\retro-app-test\`, key not included), then `python -I samples/retro-app-key/validate_set.py <run>/retro/stk`, and report what differs. Push approval is still needed for `dd69d1e` onward.
