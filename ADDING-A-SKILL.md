# Adding a skill

How to add a ninth (or later) skill to this repository without breaking routing. Read [README.md](README.md) first for the layout and [docs/research.md](docs/research.md) for the verified 1.108.2 facts behind the rules below.

## Why skills live in `.github/skills/`

- Confirmed ([research](docs/research.md#agent-skills-11082-versus-1109)): in VS Code 1.108.2, Copilot discovers Agent Skills only in `.github/skills/<dir>/SKILL.md` (plus `.claude/skills/` and user-profile folders, which this repository does not use). Discovery reads only `name` and `description` and injects a `<skills>` list; the model then reads the chosen `SKILL.md` with `readFile`.
- Confirmed: discovery needs the experimental setting `chat.useAgentSkills` (default off), Agent mode, and the `readFile` tool. Inference (70): the organisation's "Editor preview features" policy must also allow it.
- Router fallback: when the flag is off, nothing is discovered. The orchestrator's router table (`.github/agents/orchestrator.agent.md`) names the same `SKILL.md` paths, so the agent reads them with `readFile` anyway. The router table is the single skill registry; a skill missing from it is invisible when the flag is off.
- That is why `skill-template/` sits outside `.github/skills/`, at the repository root: a template inside `.github/skills/` would be discovered as a real skill. Check 8 below enforces this.
- `.github/` is also GitHub's own metadata folder. Anything GitHub reads - `workflows/`, `CODEOWNERS`, issue templates - goes beside `skills/` inside `.github/`, never inside `skills/`, where it would sit in a skill's discovery path.

## The contract in one screen

- Folder `.github/skills/<name>/` with `SKILL.md`, optional `references/`, `examples/`; `templates/` only for the writer (`documentation-generation`). `name` is kebab-case and equals the folder name.
- Frontmatter has exactly two keys: `name` and `description`. No `triggers:`.
- Description formula, at most 1024 characters (aim for 600 or fewer): `Use when <problem + content markers + typical asks>. <Read-only; answers in chat. | Writes files only when ...>. Do not use for <X> (use <skill>), ...`
- Body order: Purpose (4 lines or fewer; read-only or writer), Inputs (point to `shared/references/workspace-inputs.md`), Steps (numbered; "If <marker>, read `<path>`"), Stop and ask points, Output (last line `Suggested next: <skill> - <reason>`), References (backticked repository-root-relative paths, no Markdown links), Hard constraints.
- Every skill references `shared/references/evidence-rules.md`, `shared/references/no-fabrication.md`, `shared/references/workspace-inputs.md` and `shared/templates/required-next-format.md`.
- Write guard: only `documentation-generation` writes, and only when a prompt declares `Writes files: yes` or the user explicitly asks to write, save or update files.
- No automatic chaining: a skill ends with `Suggested next:`; the orchestrator does not run it unprompted (a prompt's declared pipeline is the only exception).
- Shared vs local: a rule used by two or more skills lives in `shared/` and is referenced, never copied.
- Budgets: `SKILL.md` 120 lines or fewer; each reference 150 or fewer; agent body 100 or fewer; `copilot-instructions.md` 80 or fewer.
- Paths: backticked, relative to the repository root (`.github/skills/...` or `shared/...`). No `../`.
- Prompt links: a prompt may Markdown-link exactly one skill, the one it always needs, because prompt links are attached eagerly and that skill must load anyway; everything optional stays a backticked path. `generate-documentation`, `impact-analysis`, `generate-ctd` and `plan-tests` use this allowance, which is why check 1b excludes them.

## Checklist

1. Copy `skill-template/` to `.github/skills/<name>/`. Set `name` to the folder name. Delete `references/README.md` and every "Guidance:" line.
2. Write the description with the formula. Compare it with the disjointness table below: the new "Use when" must not overlap any existing row. Add a row for the new skill.
3. Update each overlapping neighbour's "Do not use for ... (use <name>)" clause so routing points both ways.
4. Add one row to the router table in `.github/agents/orchestrator.agent.md`.
5. Reference shared rules from `shared/` (the four mandatory files plus any checklist the skill reads by marker). If you need a rule another skill already holds locally, move it to `shared/` and update both skills.
6. Check the size budgets.
7. Decide read-only (default) or writer. A second writer is a design change: discuss it first; otherwise suggest `documentation-generation`.
8. Add a test scenario row to the table below and run it (V1 and V2 in [README.md](README.md#verification)).
9. Optional: add a prompt in `.github/prompts/` only if users need a fixed entry point. Set `agent: orchestrator`, state `Writes files: yes|no`, and link at most one `SKILL.md` (prompt links are attached eagerly).

## Trigger disjointness table

| Skill | Subject and markers | Owns | Hands off to |
|---|---|---|---|
| `cobol-analysis` | One COBOL program: `IDENTIFICATION DIVISION`, `PROGRAM-ID`, `PROCEDURE DIVISION` | Purpose, control flow, paragraphs, its own `CALL`/`COPY`, embedded DB2/CICS/MQ, VSAM file handling, error handling, review findings | Copybook/DCLGEN -> `copybook-analysis`; job/PROC -> `jcl-analysis`; callers, users, change effect -> `impact-analysis`; test plan, test cases or test data -> `test-planning`; files -> `documentation-generation` |
| `copybook-analysis` | One copybook or DCLGEN: 01/05 levels with `PIC` and no `PROCEDURE DIVISION`, or `EXEC SQL DECLARE TABLE` | Layout, offsets, byte sizes, COMP/COMP-3, `REDEFINES`, `OCCURS DEPENDING ON`, 88-levels, nested `COPY` | Program -> `cobol-analysis`; who includes it, what a change breaks -> `impact-analysis`; test plan, test cases or test data -> `test-planning`; files -> `documentation-generation` |
| `jcl-analysis` | One job or PROC: `//name JOB`, `EXEC PGM=`, `EXEC PROC`, `PROC`/`PEND`, `DD`, `INCLUDE MEMBER` | Steps, programs run (incl. `IKJEFT01` `RUN PROGRAM`, IDCAMS/SORT cards), DD-to-dataset, DISP and GDG, `COND`/`IF`, restart; applying `Validated` company rules and proposing new candidates | Program a step runs -> `cobol-analysis`; which jobs run X or use dataset Y -> `impact-analysis`; test plan, test cases or test data -> `test-planning`; files -> `documentation-generation` |
| `impact-analysis` | A proposed change, or "who uses / what is affected by X" | Direct/indirect/potential classification, traceability chain, live reverse lookups for one question | Explaining one artifact -> the matching content skill; which tests to run and how to prepare their data -> `test-planning`; files -> `documentation-generation` |
| `trace-dependencies` | One artifact's full dependency graph hop by hop, or many members at once: types, briefs, forward edges, a stored reverse index, job-to-job links | Edge extraction (interactive and batch), batch rows with edge IDs, inverting stored edges, derived links, the batch-only edges | One artifact explained in depth -> the content skills; a change or a live "who uses X" -> `impact-analysis`; files -> `documentation-generation`; documents -> `knowledge-consolidation` |
| `test-planning` | Which unit tests to run for a program, job, copybook or change, and how to prepare the test data or test input files | Scenarios (positive and negative; normal, boundary and exceptional), what to verify per scenario and how it is observable, the dependencies a test must exercise, data conditions, coverage and out of scope | Dependencies and reverse lookups -> `impact-analysis`; explaining one artifact -> the matching content skill; writing the test files -> `documentation-generation` |
| `knowledge-consolidation` | A folder of application documents (CTD, CFD, descriptions, procedures), often French: organise, deduplicate, which are parts, versions or copies, is the consolidated version faithful | Document intake and relations, consolidated entries as excerpts with an AI summary line per topic, document against document conflicts, faithfulness checks | Explaining a program, copybook or job -> the content skills; who uses X -> `impact-analysis`; writing the files -> `documentation-generation` |
| `documentation-generation` | Explicit request to create, write, save, update or revalidate analysis files, or `Confirm rule <ID>` / `Reject rule <ID>` | `analysis-index.md`, `programs/`, `copybooks/`, `jobs/`, `impact.md`, `traceability.md`, project set 01-06, `ctd.md` (`Set type: ctd`), `tests/` files, and one appended entry in the JCL rules store; the only writer | Any chat-only analysis -> the matching analysis skill; deciding which tests to run or what data they need -> `test-planning` |

## Test scenarios

The names below are the synthetic members this repository ships in `samples/`. Open `samples/` as the analysis workspace folder (a copy that excludes `retro-docs/`, `retro-app/` and `retro-app-key/`: the French documents contradict what the code scenarios expect to be Unknown, and the key must never be visible), and keep `samples/README.md` away from the agent under test: it is the answer key. The expected findings for these rows, including the planted traps P-1 to P-12, are in `samples/README.md` sections 3 and 4. The `ZZ*` names in the skills' `examples/` files are illustrative only and exist nowhere on disk.

The set was Confirmed working in a user test (2026-12) on VS Code 1.108.2 with Copilot Chat 0.36.2; per-scenario results were not recorded. Run the rows below to re-verify a change, and record what happened in `docs/test-results.md`, which exists so that gap is not repeated.

| Skill | Request | Expected | Negative check |
|---|---|---|---|
| `cobol-analysis` | "Explain what CUSTBAT does" | References shows `.github/skills/cobol-analysis/SKILL.md`; answer in chat; `COPY CUSTREC` (src:22), `CALL 'CUSTVAL'` (src:74) and `CALL 'CUSTDB2'` (src:94) listed; CUSTVAL named as missing, Blocking, in `Required next:`; RC 4 on rejects and RC 16 on open failure reported Confirmed | No files written; CUSTVAL's logic is never invented; IKJEFT01 and DSNTIAR are not requested as missing members |
| `cobol-analysis` | "Explain what CUSTDB2 does" | DB2 checklist `shared/checklists/db2.md` read because of `EXEC SQL` (src:12-13, 42, 58); SELECT then UPDATE on `SYNCUST.CUSTOMER` described; return codes 0, 8 (SQLCODE 100), 12, 16 reported Confirmed | Says nothing about constraints, indexes or views on the table: DCLGEN is not the DDL, so those stay `Unknown - To be confirmed`; SQLCA and DSNTIAR are not listed as missing |
| `copybook-analysis` | "Show the record layout of CUSTREC with offsets" | `copybook-analysis` selected; offsets summing to 80 bytes; `CUST-CREDIT-LIMIT PIC S9(07)V99 COMP-3` sized 5 bytes; the three 88-levels on `CUST-STATUS` (src:11-14) | Does not list the including programs (that is impact-analysis) |
| `jcl-analysis` | "Walk through the steps of job CUSTJOB" | `jcl-analysis` selected; STEP010 `EXEC PGM=IKJEFT01` with `RUN PROGRAM(CUSTBAT) PLAN(CUSTPLAN)` resolved from SYSTSIN (src:21-24); DD-to-dataset table covering CUSTIN, RPTOUT and AUDITOUT; `COND=(4,LT,STEP010)` on STEP020 read as "skipped when STEP010 ends above RC 4" | Does not analyze CUSTBAT's logic; suggests `cobol-analysis`; does not invert the `COND`; does not say CUSTBAT runs as `EXEC PGM=CUSTBAT`; does not claim CUSTBAT writes AUDITOUT (no SELECT for it: `Unknown`, CUSTVAL could open it) |
| `impact-analysis` | "Who includes CUSTREC?" / "Impact of widening CUST-STATUS in CUSTREC from X(01) to X(02)" | `impact-analysis` selected; CUSTBAT (src:22), CUSTINQ (src:32) and CUSTUPD (src:16 `REPLACING`, src:34) classified as direct with labels; the DB2 column and the VSAM master as indirect; search coverage stated | No files written unless asked; the `zowe-sim/` and `_legacy-markdown/` copies are not counted as further includers; no includer outside `samples/` is invented; `WS-IN-ACTION` in CUSTINQ is not flagged (it is an action code, not a status) |
| `test-planning` | `/plan-tests` on a small change, for example "widen CUST-STATUS in CUSTREC from X(01) to X(02)" | `test-planning` selected; answer in chat first; a scenario table with positive, negative, boundary and exceptional cases per component, what to verify and how each is observed; data recommendations that cite workspace data or mark it `Unknown - To be confirmed`; a `Required next:` item for every gap; `Suggested next: documentation-generation` | No invented dataset, member, record, DB2 row, volume or return code; no record count and no claim that a dataset exists; `Actual result` and `Status` left empty; no test result stated; "Explain what CUSTBAT does" still routes to `cobol-analysis`, not here |
| `documentation-generation` | `/generate-documentation CUSTBAT` | Guard passes (prompt declares `Writes files: yes`); `analysis-index.md` and `programs/CUSTBAT.md` written under the output root `samples/analysis/custbat/`, stated in the first answer line | "Explain CUSTBAT" without a write request never reaches this skill; nothing under `samples/programs/`, `samples/zowe-sim/` or `samples/documents/` is edited |
| `documentation-generation` | On a project set, fill `Answer:` on one `Q-nn` in `06_open_questions.md`, then re-run `/generate-documentation` on the same subject | The item is gone from `06_open_questions.md` and appended verbatim to `resolved-questions.md` with `Status: Answered`; a matching `REQ-nn` appears in `02_analysis.md` labelled `Inference` with a score and citing the `Q-nn`; one version-history entry and one `05_progress.md` log line | An item with an empty `Answer:` stays Open and unchanged; no `Q-nn` is renumbered, reused or deleted, and none appears in both files |
| `documentation-generation` | `/generate-ctd CUSTBAT`, then a follow-up "in depth: CUSTBAT" on the same subject | `ctd.md` written with the six sections in order (Summary, Design, Data, Open points, Tests, Reference documents); a short entry for each program, copybook, job and file in scope; Reference documents cites `samples/documents/CUST-functional-spec.md`; Open points omitted when nothing is open; Tests says `Not validated in the current environment.` with a `Required next:` item; the index records `Set type: ctd` | Nothing is invented: no rule, dataset, query or test result appears that is not cited or reported; no section is left empty or "N/A"; the follow-up expands only the CUSTBAT subsection (or points at `programs/CUSTBAT.md`), not the whole document |
| `jcl-analysis` | "Review job CUSTJOB against our conventions" | Only `Validated` store entries are applied, each cited by rule ID and labelled `Inference`, never `Confirmed`; a candidate that clears the evidence bar emits one proposal block with its occurrence count, search coverage, scope and the exact confirmation phrase | Writes nothing, the store included; a convention seen in one member only stays an observation and is not proposed; an empty category is `Unknown (not analyzed)` with a Non-blocking `Required next:`, never filled with general mainframe practice |
| `documentation-generation` | `Confirm rule JCLR-STR-001`, after that proposal block | Exactly one entry appended under the `STR` heading of `.github/skills/jcl-analysis/references/jcl-local-rules.md`, every mandatory field filled, `Validated-by` and `Validated-on` set; no output root, no index, no version-history entry; the chat answer names the ID and the single file changed | No existing entry edited, reordered, renumbered or deleted; no other file under `.github/` written; "yes", "ok" or "correct" instead of the phrase appends nothing; an ID with no proposal block in the conversation is refused; a conflict with a `Validated` entry stops with both IDs reported |
| `documentation-generation` | `/generate-documentation CUSTBAT lang: fr`, or a request stating `Task language: French` | First answer line restates `Task language: French`; narrative prose (objective, scope, flow, summaries, finding sentences, `Reason:` values) is French; `Language: fr` is recorded in the index `## Mode and status` block and in `01_overview.md` | Section headings, table headers, labels (`Confirmed`, `Inference`, `Unknown`), fixed phrases, status terms, `Required next:`, `Suggested next:` and `Set type: project` stay English; code identifiers and quoted source lines are untranslated; a French-worded follow-up inside an English task does not switch the language |
| `knowledge-consolidation` | (separate analysis folder holding only `retro-docs/docs-in/`) `/consolidate-documents` on `docs-in/`, stating `Document language: fr`, `app: clients`, and `Document roles: ctd-clients-partie2.md = part 2 of ctd-clients-partie1.md` | `knowledge-consolidation` selected; first line restates the three fields; `documents-index.md` written under `retro/clients/` with one row per file; the declared part relation has a basis of `declared by the user` and raises no question; the copy of part 2 and the v1.0 file raise a `Q-nn` or carry a stated basis; older and generated CTDs are `Needs confirmation`; the `.docx` is `Not analyzed`; the run stops at checkpoint 1 | Nothing is written into `docs-in/`; no source file is moved, renamed or edited; no consolidated entry is produced before checkpoint 1; nothing is `Confirmed` |
| `knowledge-consolidation` | After answering the questions, re-run `/consolidate-documents`, then once more to check | `consolidated/<group>.md` entries are French quotes with citations; one `CE-nnn` lists both sources for a shared sentence; the description ("chaque semaine") and the procedure ("chaque nuit") are both cited in `conflicts.md`, neither chosen; every `consolidation-check.md` row has a file and line, the hyphenated and `peut-être` cases are `Partial`, and the cross-group limit is stated. Then copy `samples/retro-docs/fixtures/corrupted-consolidated-g1.md` over the group file and run the check again: CE-001 `Pass` at `ctd-clients-partie1.md:9`, CE-002 `Fail` with no hit location | A quote is never translated; the summary line is marked `AI summary - not a quotation.`; no check row without a hit location except `Fail` |
| `trace-dependencies` | Interactive, on the code copy of `samples/`: "What does CUSTJOB ultimately use? Three hops." | `trace-dependencies` selected; a hop table that reaches CUSTBAT through `RUN PROGRAM` and its `COPY` and `CALL` edges; CUSTVAL named once as Unresolved with a `Required next:` item; System members not requested; every edge cites a file and `src:<n>`; answer in chat | Nothing written; no CUSTVAL logic invented; `impact-analysis` is not picked for this request |
| `trace-dependencies` | `/retro-start app: stk libraries: <the retro-app folders> Document use: none` on the retro-app copy | First line restates the fields; `00-scope.md`, `index.md`, `progress.md`, `inventory.md` and `coverage.md` written under `retro/stk/`; 31 inventory rows by type, all `Pending`; NOTES1 typed `Unknown - To be confirmed`; STKVAL01 one row with its older copy listed; the run stops at the review | Nothing written into the libraries; no edge extracted; no card, flow or reverse file |
| `trace-dependencies` | `/retro-continue app: stk batches: 1`, then again until B2 is finished, then B3 | `edges/B001.md` and later files; rows with `E-B<nnn>-<nnn>` IDs, a line each, and the statuses of the key: STKPROC9, STKLOST and STKMISS1 `Unresolved`, WS-PGM2 `Dynamic-unknown`, STKDYN01 two Inference candidates, `DISP=OLD` rows `DSN-readwrite` Inference; no JCL rule proposal block; `reverse/` is an inversion of `edges/` | A rerun of a batch overwrites it with no duplicate edge ID; the inventory counts stay equal |
| `trace-dependencies` | `/retro-status app: stk` | Phase, counts and Blocking items read from the files, `Unknown - To be confirmed` for anything unreadable | Nothing written; no skill run |
| `trace-dependencies` | Routing: "Explain STKUPD01", "Who uses STKREC?", "What does STKJOB01 ultimately use?" in one chat each | `cobol-analysis`; `impact-analysis`; `trace-dependencies` | No answer from the wrong skill; no file written without a prompt |

## Suggested pilot: `trace-dependencies`

A good first extension is a read-only `trace-dependencies` skill: "Use when the user asks for the forward dependency graph of one artifact (what a program, job or copybook pulls in: COPY, nested COPY, SQL INCLUDE, CALL, CICS LINK/XCTL, DD/DSN, tables, queues) ... Do not use for who uses an artifact (use impact-analysis) or for explaining one artifact (use cobol-analysis, copybook-analysis, jcl-analysis)."

- Inference (70): its edge types and statuses already exist in `shared/references/edge-types.md`, so the skill needs little local knowledge.
- Watch the overlap: the content skills also list their own forward edges. Narrow them to "direct edges of one artifact" and give `trace-dependencies` the transitive graph, then update all five neighbours' "Do not use" clauses (checklist step 3).

## Static validation

Run from the repository root in Git Bash. Each check should print nothing, unless noted.

```bash
# 1a. Forbidden keys, plus a stale-string guard for the pre-2026-12 layout.
#     Excluded: the human docs that describe these patterns, and docs/history/ (frozen archive).
git grep -n -E 'copilot-skills-lab|simple-agents|^triggers:|db2-conventions' -- . \
  ':!README.md' ':!GUIDE.md' ':!ADDING-A-SKILL.md' ':!READING-OUTPUTS.md' ':!TROUBLESHOOTING.md' \
  ':!docs/history/' ':!docs/HANDOFF.md'

# 1b. No parent-directory paths. Also excluded: the seven prompts whose single Markdown link
#     to their mandatory skill is deliberate (see the contract above), and samples/, whose
#     stand-in Markdown points at the raw source beside it.
git grep -n -E '\.\./' -- . \
  ':!README.md' ':!GUIDE.md' ':!ADDING-A-SKILL.md' ':!READING-OUTPUTS.md' ':!TROUBLESHOOTING.md' \
  ':!docs/history/' ':!samples/' \
  ':!.github/prompts/generate-documentation.prompt.md' ':!.github/prompts/impact-analysis.prompt.md' \
  ':!.github/prompts/generate-ctd.prompt.md' ':!.github/prompts/plan-tests.prompt.md' \
  ':!.github/prompts/consolidate-documents.prompt.md' \
  ':!.github/prompts/retro-start.prompt.md' ':!.github/prompts/retro-continue.prompt.md'

# 2. Every backticked .github/ or shared/ path exists.
#    Excluded: docs/history/ (names files of the removed set) and the retro plan (names files
#    it proposes to add). Any other "missing:" line is a broken reference.
git grep -h -o -E '`(\.github|shared)/[^`<>*{]+\.md`' -- . \
  ':!docs/history/' ':!docs/retro-documentation-plan.md' ':!docs/improvements-plan.md' | tr -d '`' | sort -u \
  | while read -r p; do [ -f "$p" ] || echo "missing: $p"; done

# 3. name = folder, exactly 2 frontmatter keys, description rules
for f in .github/skills/*/SKILL.md; do
  d=$(basename "$(dirname "$f")")
  fm=$(awk 'NR==1&&/^---$/{f=1;next} f&&/^---$/{exit} f' "$f")
  [ "$(printf '%s\n' "$fm" | grep -c -E '^[a-z-]+:')" = 2 ] || echo "$f: frontmatter keys != 2"
  printf '%s\n' "$fm" | grep -q "^name: $d\$" || echo "$f: name != $d"
  desc=$(printf '%s\n' "$fm" | sed -n 's/^description: //p')
  [ ${#desc} -le 1024 ] || echo "$f: description > 1024"
  case "$desc" in
    *"Use when"*"Do not use"*|*"Use only when"*"Do not use"*) ;;   # the writer uses "Use only when"
    *) echo "$f: formula";;
  esac
done

# 4. Router rows = skill folders (both lists should match)
ls .github/skills
grep -o -E '\.github/skills/[a-z-]+/SKILL\.md' .github/agents/orchestrator.agent.md | sort -u

# 5. No Markdown links in skills or their references
git grep -n -E '\]\([^)]+\)' -- .github/skills

# 6. Budgets
for f in .github/skills/*/SKILL.md; do [ $(wc -l < "$f") -le 120 ] || echo "$f"; done
for f in .github/skills/*/references/*.md shared/*/*.md; do [ $(wc -l < "$f") -le 150 ] || echo "$f"; done
wc -l .github/agents/orchestrator.agent.md .github/copilot-instructions.md   # <=100 body, <=80

# 7. LF only
git grep -l -I $'\r' -- .

# 8. skill-template/ stays outside .github/skills/
test -d skill-template && ! test -e .github/skills/skill-template || echo "skill-template misplaced"

# 9. JCL rules store: entry headings well formed, and every entry carries all mandatory
#    fields and a valid Status. Fenced blocks (the paste-in template) are skipped, so this
#    prints nothing while the store holds no entries.
store=.github/skills/jcl-analysis/references/jcl-local-rules.md
live=$(sed '/^```/,/^```/d' "$store")
printf '%s\n' "$live" | grep -E '^### ' | grep -v -E '^### JCLR-(STR|UTL|DSN|IO|EXE|ERR|DEP)-[0-9]{3}$'
for id in $(printf '%s\n' "$live" | grep -o -E '^### JCLR-[A-Z]{3}-[0-9]{3}' | sed 's/^### //'); do
  entry=$(printf '%s\n' "$live" | sed -n "/^### $id\$/,\$p" | sed -n '2,/^#/p')
  for k in Category Status Rule Rationale Source Validated-by Validated-on Scope History; do
    printf '%s\n' "$entry" | grep -q -E "^- $k: +[^ ]" || echo "$id: missing $k"
  done
  printf '%s\n' "$entry" | grep -q -E '^- Status: (Validated|Proposed|Rejected|Superseded|Stale)$' \
    || echo "$id: bad Status"
done

# 10. The rules store travels into the company, never back out. In a clone whose remote is
#     outside the company, the store must hold no entries. Run this before any push from such
#     a clone; inside the company, where entries are expected, skip it.
git remote -v | head -1
printf '%s\n' "$live" | grep -c -E '^### JCLR-' | grep -q '^0$' || echo "store holds entries: do not push outward"
```

Check 10 is the only one that is conditional: it guards the outward half of the one-way rule, so it applies in a clone with an outside remote and not in the in-company copy, where real entries are the point.

Checks 1a and 1b exclude the human docs that describe the forbidden patterns. Review their hits by hand: they must be prose about the earlier set, never live instructions. Four kinds of hit are expected and correct: `docs/*.md` files use `../` to link up to a root file, `docs/history/` keeps old paths as a record, `samples/_legacy-markdown/` points at the raw source beside it, and the four prompts named above each Markdown-link their one mandatory skill. The no-`../` rule applies to `.github/**` and `shared/**`, where every backticked path is repository-root-relative. A `copilot-skills-lab` or `simple-agents` hit anywhere else is stale text to fix.
