# Adding a skill

How to add a seventh (or later) skill to this repository without breaking routing. Read [README.md](README.md) first for the layout and [docs/research.md](docs/research.md) for the verified 1.108.2 facts behind the rules below.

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
| `jcl-analysis` | One job or PROC: `//name JOB`, `EXEC PGM=`, `EXEC PROC`, `PROC`/`PEND`, `DD`, `INCLUDE MEMBER` | Steps, programs run (incl. `IKJEFT01` `RUN PROGRAM`, IDCAMS/SORT cards), DD-to-dataset, DISP and GDG, `COND`/`IF`, restart | Program a step runs -> `cobol-analysis`; which jobs run X or use dataset Y -> `impact-analysis`; test plan, test cases or test data -> `test-planning`; files -> `documentation-generation` |
| `impact-analysis` | A proposed change, or "who uses / what is affected by X" | Direct/indirect/potential classification, traceability chain, all reverse lookups | Explaining one artifact -> the matching content skill; which tests to run and how to prepare their data -> `test-planning`; files -> `documentation-generation` |
| `test-planning` | Which unit tests to run for a program, job, copybook or change, and how to prepare the test data or test input files | Scenarios (positive and negative; normal, boundary and exceptional), what to verify per scenario and how it is observable, the dependencies a test must exercise, data conditions, coverage and out of scope | Dependencies and reverse lookups -> `impact-analysis`; explaining one artifact -> the matching content skill; writing the test files -> `documentation-generation` |
| `documentation-generation` | Explicit request to create, write, save, update or revalidate analysis files | `analysis-index.md`, `programs/`, `copybooks/`, `jobs/`, `impact.md`, `traceability.md`, project set 01-06, `ctd.md` (`Set type: ctd`), `tests/` files; the only writer | Any chat-only analysis -> the matching analysis skill; deciding which tests to run or what data they need -> `test-planning` |

## Test scenarios

The sample names come from the skills' `examples/` files. This repository ships no source: place synthetic members with these names in the analysis folder (for example `programs/`, `jcl/`, `proc/`, `documents/`) before testing.

The set was Confirmed working in a user test (2026-12) on VS Code 1.108.2 with Copilot Chat 0.36.2; per-scenario results were not recorded. Run the rows below to re-verify a change.

| Skill | Request | Expected | Negative check |
|---|---|---|---|
| `cobol-analysis` | "Explain what ZZBILL01 does" | References shows `.github/skills/cobol-analysis/SKILL.md`; answer in chat; `COPY ZZCUST01`, `COPY ZZDAT01`, `CALL 'ZZRATE02'` listed; DB2 checklist read because of `EXEC SQL` | No files written |
| `copybook-analysis` | "Show the record layout of ZZCUST01 with offsets" | `copybook-analysis` selected; offsets, COMP-3 size, 88-levels | Does not list including programs (that is impact-analysis) |
| `jcl-analysis` | "Walk through the steps of job ZZBILJOB" | `jcl-analysis` selected; STEP02 `EXEC ZZBPROC` resolved or listed as Required next; DD-to-dataset table | Does not analyze ZZBILL01 logic; suggests `cobol-analysis` |
| `impact-analysis` | "Who includes ZZCUST01?" / "Impact of widening CUST-STATUS in ZZCUST01" | `impact-analysis` selected; ZZBILL01, ZZREPT02 classified with labels; search coverage stated | No files written unless asked |
| `test-planning` | `/plan-tests` on a small change, for example "widen CUST-STATUS in ZZCUST01 from X(01) to X(02)" | `test-planning` selected; answer in chat first; a scenario table with positive, negative, boundary and exceptional cases per component, what to verify and how each is observed; data recommendations that cite workspace data or mark it `Unknown - To be confirmed`; a `Required next:` item for every gap; `Suggested next: documentation-generation` | No invented dataset, member, record, DB2 row, volume or return code; no record count and no claim that a dataset exists; `Actual result` and `Status` left empty; no test result stated; "Explain what ZZBILL01 does" still routes to `cobol-analysis`, not here |
| `documentation-generation` | `/generate-documentation ZZBILL01` | Guard passes (prompt declares `Writes files: yes`); `analysis-index.md` and `programs/ZZBILL01.md` written | "Explain ZZBILL01" without a write request never reaches this skill |
| `documentation-generation` | On a project set, fill `Answer:` on one `Q-nn` in `06_open_questions.md`, then re-run `/generate-documentation` on the same subject | The item is gone from `06_open_questions.md` and appended verbatim to `resolved-questions.md` with `Status: Answered`; a matching `REQ-nn` appears in `02_analysis.md` labelled `Inference` with a score and citing the `Q-nn`; one version-history entry and one `05_progress.md` log line | An item with an empty `Answer:` stays Open and unchanged; no `Q-nn` is renumbered, reused or deleted, and none appears in both files |
| `documentation-generation` | `/generate-ctd ZZBILL01`, then a follow-up "in depth: ZZBILL01" on the same subject | `ctd.md` written with the six sections in order (Summary, Design, Data, Open points, Tests, Reference documents); a short entry for each program, copybook, job and file in scope; Open points omitted when nothing is open; Tests says `Not validated in the current environment.` with a `Required next:` item; the index records `Set type: ctd` | Nothing is invented: no rule, dataset, query or test result appears that is not cited or reported; no section is left empty or "N/A"; the follow-up expands only the ZZBILL01 subsection (or points at `programs/ZZBILL01.md`), not the whole document |
| `documentation-generation` | `/generate-documentation ZZBILL01 lang: fr`, or a request stating `Task language: French` | First answer line restates `Task language: French`; narrative prose (objective, scope, flow, summaries, finding sentences, `Reason:` values) is French; `Language: fr` is recorded in the index `## Mode and status` block and in `01_overview.md` | Section headings, table headers, labels (`Confirmed`, `Inference`, `Unknown`), fixed phrases, status terms, `Required next:`, `Suggested next:` and `Set type: project` stay English; code identifiers and quoted source lines are untranslated; a French-worded follow-up inside an English task does not switch the language |

## Suggested pilot: `trace-dependencies`

A good first extension is a read-only `trace-dependencies` skill: "Use when the user asks for the forward dependency graph of one artifact (what a program, job or copybook pulls in: COPY, nested COPY, SQL INCLUDE, CALL, CICS LINK/XCTL, DD/DSN, tables, queues) ... Do not use for who uses an artifact (use impact-analysis) or for explaining one artifact (use cobol-analysis, copybook-analysis, jcl-analysis)."

- Inference (70): its edge types and statuses already exist in the "Forward edges" section of `shared/references/dependency-search.md`, so the skill needs little local knowledge.
- Watch the overlap: the content skills also list their own forward edges. Narrow them to "direct edges of one artifact" and give `trace-dependencies` the transitive graph, then update all five neighbours' "Do not use" clauses (checklist step 3).

## Static validation

Run from the repository root in Git Bash. Each check should print nothing, unless noted.

```bash
# 1a. Forbidden keys, plus a stale-string guard for the pre-2026-12 layout.
#     Excluded: the human docs that describe these patterns, and docs/history/ (frozen archive).
git grep -n -E 'copilot-skills-lab|simple-agents|^triggers:|db2-conventions' -- . \
  ':!README.md' ':!GUIDE.md' ':!ADDING-A-SKILL.md' ':!READING-OUTPUTS.md' ':!TROUBLESHOOTING.md' \
  ':!docs/history/' ':!docs/HANDOFF.md'

# 1b. No parent-directory paths. Also excluded: the four prompts whose single Markdown link
#     to their mandatory skill is deliberate (see the contract above).
git grep -n -E '\.\./' -- . \
  ':!README.md' ':!GUIDE.md' ':!ADDING-A-SKILL.md' ':!READING-OUTPUTS.md' ':!TROUBLESHOOTING.md' \
  ':!docs/history/' \
  ':!.github/prompts/generate-documentation.prompt.md' ':!.github/prompts/impact-analysis.prompt.md' \
  ':!.github/prompts/generate-ctd.prompt.md' ':!.github/prompts/plan-tests.prompt.md'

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
```

Checks 1a and 1b exclude the human docs that describe the forbidden patterns. Review their hits by hand: they must be prose about the earlier set, never live instructions. Three kinds of hit are expected and correct: `docs/*.md` files use `../` to link up to a root file, `docs/history/` keeps old paths as a record, and the four prompts named above each Markdown-link their one mandatory skill. The no-`../` rule applies to `.github/**` and `shared/**`, where every backticked path is repository-root-relative. A `copilot-skills-lab` or `simple-agents` hit anywhere else is stale text to fix.
