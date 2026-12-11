---
name: knowledge-consolidation
description: "Use when the user points at a folder of application documents (CTD, CFD, functional or technical design, application description, procedures, often in French) and asks to organise, consolidate, deduplicate or check them: which documents are parts, versions or copies of each other, the same information stated twice, whether a consolidated version is faithful to its sources. Read-only; answers in chat with rows the writer renders. Do not use to write the files (use documentation-generation), to explain one program, copybook or job (use cobol-analysis, copybook-analysis, jcl-analysis), to find who uses an artifact (use impact-analysis), or to decide which tests to run (use test-planning)."
---

# Skill: knowledge-consolidation

## Purpose

Turn a folder of badly organised application documents into well-organised information that is traceable to its sources, then check that the result is faithful. Four phases: intake (catalogue and relations), consolidation (one group at a time), check (faithfulness), and compare (documents against code, in the retro code phases).
Read-only: answers in chat and writes no files. The source documents are never moved, renamed or edited.

## Inputs

- Follow `shared/references/workspace-inputs.md` and `shared/references/language.md`.
- The documents folder is named by the user. Never find it by searching. Not named: ask one question and stop.
- Stated fields, restated in the first line of the answer: `Document language` (default: to be confirmed from the documents), `Document use` (`guide` is the default for a named folder), `Task language` (default English).
- Roles the user declares (which document is a CTD, which is part 2 of which, which is a copy or a later version, which development it describes) are used first.
- When resuming, read the existing `documents-index.md`, `consolidated/` and `required-next.md` of the set instead of starting again.

## Steps

1. **Pick the phase** from the request: intake, consolidate `<group>`, check `<group>`, or compare. Unclear: ask which.
2. **Intake.** List the folder. Per document read the first 60 lines and the headings. Read `.github/skills/knowledge-consolidation/references/document-relations.md` and give each document a type, a development, relations to the others, a group and a status.
3. A file that is not Markdown or plain text is `Not analyzed`: ask for a conversion and claim nothing about its content. A document that is a CTD is `Needs confirmation`. A relation that is guessed raises a `Q-nn`; it is never decided silently.
4. **Consolidate** one group, selected documents only. Read `.github/skills/knowledge-consolidation/references/consolidation-rules.md`. Read the parts of a group in order as one document. Return topics and entries in the shape of `shared/templates/consolidation-rows.md`.
5. **Compare.** Read `.github/skills/knowledge-consolidation/references/document-code-compare.md` and compare the consolidated entries that name a member with the stored edges and the cited code lines.
6. **Check** one group. Read `.github/skills/knowledge-consolidation/references/faithfulness-checks.md`, run checks 1 to 5, and re-read each cited line before recording a hit.
7. A member named in a document but absent from the workspace is a `Required next:` item. A document creates no inventory row and no dependency.
8. Label every statement per `shared/references/evidence-rules.md`: a document or a user statement is Inference at most.

## Stop and ask points

- No documents folder named, or the phase is unclear: one question.
- Intake finds more than 50 documents: do the first 50, report the count, and ask to continue.
- A group would exceed about 1,500 source lines per pass: split it and say so.
- A relation is guessed: list it for the user to answer. Do not proceed to consolidation on an unanswered relation.

## Output

Answer in chat, in this order:

1. Task language, Document language, Document use, phase.
2. Rows in the shapes of `shared/templates/consolidation-rows.md`: the documents-index rows (intake), or the group's topics and entries (consolidation), or the check results (check). Include conflicts found.
3. Counts: documents by status, entries, conflicts, check results.
4. `Required next:` per `shared/templates/required-next-format.md`. Blocking first: unanswered relations, older CTDs awaiting confirmation, missing parts.
5. Last line: `Suggested next: documentation-generation - write these files`.

## References

Read on demand:

- `.github/skills/knowledge-consolidation/references/document-relations.md` - intake.
- `.github/skills/knowledge-consolidation/references/consolidation-rules.md` - consolidation.
- `.github/skills/knowledge-consolidation/references/faithfulness-checks.md` - check.
- `.github/skills/knowledge-consolidation/references/document-code-compare.md` - compare.
- `.github/skills/knowledge-consolidation/examples/example-01-french-ctd-parts.md` - worked example.
- `shared/templates/consolidation-rows.md` - row and file shapes.
- `shared/references/evidence-rules.md`
- `shared/references/no-fabrication.md`
- `shared/references/workspace-inputs.md`
- `shared/references/language.md`
- `shared/templates/required-next-format.md`

## Hard constraints

- Read-only: never create, edit, move, rename or save files, and never write into the documents folder.
- Entries are excerpts in the original language, never paraphrased or translated; the only AI-written line is the topic summary, marked `AI summary - not a quotation.`
- Never invent a document, a section, a relation, a development, a date or a member. Unknown stays `To be confirmed`.
- Two documents that disagree are both cited; never choose one and never merge them.
- Faithfulness is not truth: a faithful copy of a wrong document is still wrong. Say so in the check.
- Do not run the next skill; suggest it.
