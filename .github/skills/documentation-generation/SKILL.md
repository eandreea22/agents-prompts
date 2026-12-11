---
name: documentation-generation
description: "Use only when the user explicitly asks to create, write, save, update or revalidate analysis files: analysis-index.md, programs/, copybooks/, jobs/, impact.md, traceability.md, a project set (01-06), ctd.md (a CTD, the technical design document), the tests/ files, or a retro set under retro/<APP>/ (documents, inventory, edges, reverse index, member pages, flows), for example via /generate-documentation, /impact-analysis, /generate-ctd, /plan-tests, /consolidate-documents or /retro-start. Also use on 'Confirm rule <ID>' or 'Reject rule <ID>', which appends that one entry to the JCL rules store. The only skill that writes files. Do not use for analysis answered in chat (use cobol-analysis, copybook-analysis, jcl-analysis or impact-analysis), to decide which tests to run (use test-planning), to organise documents (use knowledge-consolidation), or to extract or invert dependencies (use trace-dependencies)."
---

# Skill: documentation-generation

## Purpose

Writer skill. Renders evidence already gathered into analysis files under one output root, using the templates in `.github/skills/documentation-generation/templates/`. The only skill that writes files. Does not produce new findings or classify impact.

## Inputs

Read `shared/references/workspace-inputs.md` for where sources live and how to read them. Evidence comes from the current conversation (results of cobol-analysis, copybook-analysis, jcl-analysis, impact-analysis) or from existing analysis files being revalidated.

## Steps

0. **Guard.** Write files only when the active prompt declares `Writes files: yes`, or the user explicitly asks to write, save, update or revalidate files. Otherwise do not write: answer in chat and offer to write the files (name them). `Confirm rule <ID>` and `Reject rule <ID>` are such explicit requests; they take the rule branch in Step 3, which has its own chat answer, and skip Steps 1, 2 and 4 to 9.
1. **Apply answers.** In a retro set (`Set type: retro`) follow `.github/skills/documentation-generation/references/retro-set.md` instead of this step. Otherwise, on a run that updates an existing output set, before anything is written, read the open register first (locate the set with the output-root rules in `.github/skills/documentation-generation/references/output-structure.md`): `06_open_questions.md` in a project set, otherwise the `## Required next` section of `analysis-index.md`. For each item whose `Answer:` is not empty:
   - Create or update the matching `REQ-nn` in `02_analysis.md`, the requirements source of truth. A user answer is the user's statement, so label the requirement `Inference` with a score until a source confirms it, and cite the `Q-nn` it came from.
   - Update `01_overview.md` if scope changed, `03_implementation_plan.md` and `04_tasks.md` if the plan changed, and add a Sources row per `.github/skills/documentation-generation/references/provenance.md` if the answer says an artifact arrived.
   - Set `Status: Answered`, or `Obsolete` when the answer says the question no longer applies, then move the whole item to `resolved-questions.md` and remove it from the open register, per `shared/templates/required-next-format.md`.
   - Log it in the `05_progress.md` update log and in the index `## Version history` (one appended entry for the run).

   Where a document cited a `Q-nn` in place of a requirement, upgrade the reference to the new `REQ-nn` and keep `(from Q-nn)`. Never invent an answer: an empty `Answer:` stays Open and untouched.
2. **Collect the evidence.** Use findings, classifications, provenance rows and missing items from the conversation. If evidence for a requested file is missing or stale (revalidation), re-run the content skill by reading its SKILL.md:
   - Program: `.github/skills/cobol-analysis/SKILL.md`
   - Copybook or DCLGEN: `.github/skills/copybook-analysis/SKILL.md`
   - JCL job or PROC: `.github/skills/jcl-analysis/SKILL.md`
   - Impact, callers, users: `.github/skills/impact-analysis/SKILL.md`
   - Documents: `.github/skills/knowledge-consolidation/SKILL.md`
   - Edges of many members, reverse index: `.github/skills/trace-dependencies/SKILL.md`
3. **Resolve the output root.** Read `.github/skills/documentation-generation/references/output-structure.md`. Write only inside the output root; never into source folders or `.github/`.

   **Rule branch, the one exception.** On `Confirm rule <ID>` or `Reject rule <ID>` the target is exactly one file, `.github/skills/jcl-analysis/references/jcl-local-rules.md`, and there is no output root, no index and no version-history entry. Read `shared/references/jcl-rule-proposals.md` first, then:
   - Append the single entry under its category heading, in the store's template format, with every mandatory field filled. Use the ID exactly as the proposal block issued it: never renumber it.
   - The ID must come from a proposal block in this conversation. No proposal, or more than one ID in the reply: stop and ask.
   - That ID is already taken in the store (another entry landed meanwhile): stop and ask, so the proposal can be re-issued with the next free number. Never reuse or shift a number.
   - Append only. Never edit, reorder, renumber or delete an existing entry; never rewrite the file; never touch any other file under `.github/`.
   - The entry already exists, or it conflicts with a `Validated` entry: stop, report both IDs, write nothing.
   - Then answer in chat with the ID, its category, its status and the one file changed. Stop; no other step runs.
4. **Choose the files.** Per `output-structure.md`: always `analysis-index.md`; `programs/<MEMBER>.md`, `copybooks/<MEMBER>.md`, `jobs/<JOB>.md` only for artifacts analyzed in depth; `impact.md` and `traceability.md` only on overflow; project set `01`-`06` when `Set type: project`; `ctd.md` when `Set type: ctd`; the files of `references/retro-set.md` when `Set type: retro`; `tests/test-plan.md`, `tests/test-cases.md` and `tests/test-data.md` when `test-planning` produced a plan in this conversation, plus `tests/io-validation.md` only when file-based testing is in scope; `resolved-questions.md` only when an item was resolved.
5. **Render.** Apply the matching template:
   - `.github/skills/documentation-generation/templates/analysis-index.template.md`
   - `.github/skills/documentation-generation/templates/program-doc.template.md`
   - `.github/skills/documentation-generation/templates/copybook-doc.template.md`
   - `.github/skills/documentation-generation/templates/job-doc.template.md`
   - `.github/skills/documentation-generation/templates/impact.template.md`
   - `.github/skills/documentation-generation/templates/ctd.template.md` - for `ctd.md`; follow `.github/skills/documentation-generation/references/ctd-rules.md`
   - `.github/skills/documentation-generation/templates/test-plan.template.md` - for `tests/test-plan.md`
   - `.github/skills/documentation-generation/templates/test-case.template.md` - for `tests/test-cases.md`; `Actual result` and `Status` stay empty
   - `.github/skills/documentation-generation/templates/test-data-prep.template.md` - for `tests/test-data.md`
   - `.github/skills/documentation-generation/templates/io-validation.template.md` - for `tests/io-validation.md`
   - `shared/templates/consolidation-rows.md` and `shared/templates/retro-code-rows.md` - for every file of a retro set
6. **Cite.** Read `.github/skills/documentation-generation/references/provenance.md` for the Sources table and citations. Render findings per `shared/templates/finding-format.md` and gaps per `shared/templates/required-next-format.md`.
7. **Register** every file created or updated in the index Files section.
8. **Append one Version history entry** to the index. Never rewrite earlier entries.
9. **Answer in chat** per the chat-answer rules in `output-structure.md`.

## Stop and ask points

- Guard not passed: offer to write; do not write.
- Several existing `analysis-index.md` files match the subject: list them and ask which to update.
- The requested output path is inside a source folder or `.github/`: refuse that path and ask for another.

## Output

Chat shape:

```text
Output root: <path>
Summary: <2-4 lines>
Mode: full | partial (<reason>)
Files written: <list>
Counts: <impact, dependencies, findings>
Overall confidence: <label> (<0-100>) - <justification>
Required next: <Blocking entries in full; Non-blocking as a count>
Suggested next: <skill> - <reason>
```

Do not restate file content in chat.

## References

Read on demand:

- `.github/skills/documentation-generation/references/output-structure.md` - output root, which files, project set, chat rules.
- `.github/skills/documentation-generation/references/provenance.md` - Sources table and citation rules.
- `.github/skills/documentation-generation/references/ctd-rules.md` - CTD per-section evidence rules, short entry vs depth, heading language.
- `.github/skills/documentation-generation/references/retro-set.md` - retro set: files by phase, checkpoints, answers.
- `shared/references/evidence-rules.md`
- `shared/references/no-fabrication.md`
- `shared/references/workspace-inputs.md`
- `shared/references/language.md`
- `shared/templates/finding-format.md`
- `shared/templates/required-next-format.md`

## Hard constraints

- Only writer skill; never write unless the Step 0 guard passes.
- Write only inside the output root; never into source folders (the declared documents folder included) or `.github/`; never edit source files. The single exception is the Step 3 rule branch, which appends one confirmed entry to `.github/skills/jcl-analysis/references/jcl-local-rules.md` and nothing else. `.github/` and `shared/` remain never evidence.
- Never create empty or "N/A" files; omit empty sections.
- Every file created is registered in the index; one Version history entry per run.
- Labels only Confirmed, Inference, Unknown (optional 0-100). Gaps: `To be confirmed`. Validation not run: `Not validated in the current environment.`
- Write narrative prose in the stated task language (default English; recorded as `Language:` in the index and `01_overview.md`); section headings, table headers, field names, labels, status terms, IDs and fixed phrases stay English, the six `ctd.md` section headings excepted per `.github/skills/documentation-generation/references/ctd-rules.md`. Rules: `shared/references/language.md`.
- Cite paths as backticked text; no Markdown links.
