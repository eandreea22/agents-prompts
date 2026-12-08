---
name: documentation-generation
description: "Use only when the user explicitly asks to create, write, save, update or revalidate analysis files: analysis-index.md, programs/<MEMBER>.md, copybooks/<MEMBER>.md, jobs/<JOB>.md, impact.md, traceability.md, or a project set (01-06), for example via /generate-documentation or /impact-analysis. The only skill that writes files. Do not use for analysis or questions answered in chat (use cobol-analysis, copybook-analysis, jcl-analysis or impact-analysis)."
---

# Skill: documentation-generation

## Purpose

Writer skill. Renders evidence already gathered into analysis files under one output root, using the templates in `.github/skills/documentation-generation/templates/`. The only skill that writes files. Does not produce new findings or classify impact.

## Inputs

Read `shared/references/workspace-inputs.md` for where sources live and how to read them. Evidence comes from the current conversation (results of cobol-analysis, copybook-analysis, jcl-analysis, impact-analysis) or from existing analysis files being revalidated.

## Steps

0. **Guard.** Write files only when the active prompt declares `Writes files: yes`, or the user explicitly asks to write, save, update or revalidate files. Otherwise do not write: answer in chat and offer to write the files (name them).
1. **Collect the evidence.** Use findings, classifications, provenance rows and missing items from the conversation. If evidence for a requested file is missing or stale (revalidation), re-run the content skill by reading its SKILL.md:
   - Program: `.github/skills/cobol-analysis/SKILL.md`
   - Copybook or DCLGEN: `.github/skills/copybook-analysis/SKILL.md`
   - JCL job or PROC: `.github/skills/jcl-analysis/SKILL.md`
   - Impact, callers, users: `.github/skills/impact-analysis/SKILL.md`
2. **Resolve the output root.** Read `.github/skills/documentation-generation/references/output-structure.md`. Write only inside the output root; never into source folders or `.github/`.
3. **Choose the files.** Per `output-structure.md`: always `analysis-index.md`; `programs/<MEMBER>.md`, `copybooks/<MEMBER>.md`, `jobs/<JOB>.md` only for artifacts analyzed in depth; `impact.md` and `traceability.md` only on overflow; project set `01`-`06` when `Set type: project`.
4. **Render.** Apply the matching template:
   - `.github/skills/documentation-generation/templates/analysis-index.template.md`
   - `.github/skills/documentation-generation/templates/program-doc.template.md`
   - `.github/skills/documentation-generation/templates/copybook-doc.template.md`
   - `.github/skills/documentation-generation/templates/job-doc.template.md`
   - `.github/skills/documentation-generation/templates/impact.template.md`
5. **Cite.** Read `.github/skills/documentation-generation/references/provenance.md` for the Sources table and citations. Render findings per `shared/templates/finding-format.md` and gaps per `shared/templates/required-next-format.md`.
6. **Register** every file created or updated in the index Files section.
7. **Append one Version history entry** to the index. Never rewrite earlier entries.
8. **Answer in chat** per the chat-answer rules in `output-structure.md`.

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
- `shared/references/evidence-rules.md`
- `shared/references/no-fabrication.md`
- `shared/references/workspace-inputs.md`
- `shared/templates/finding-format.md`
- `shared/templates/required-next-format.md`

## Hard constraints

- Only writer skill; never write unless the Step 0 guard passes.
- Write only inside the output root; never into source folders or `.github/`; never edit source files.
- Never create empty or "N/A" files; omit empty sections.
- Every file created is registered in the index; one Version history entry per run.
- Labels only Confirmed, Inference, Unknown (optional 0-100). Gaps: `To be confirmed`. Validation not run: `Not validated in the current environment.`
- Cite paths as backticked text; no Markdown links.
