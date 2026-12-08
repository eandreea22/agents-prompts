# references/ - what goes here

This folder holds knowledge that only this skill needs. The skill's `SKILL.md` reads a file here on demand, from a conditional step ("If <marker>, read `.github/skills/<skill-name>/references/<file>.md`") or from its References list. Delete this README when you copy the template.

## Put it in this skill's references/ when

- Only this skill uses the rule, for example how to resolve a `CALL` (cobol-analysis) or how `COND` works (jcl-analysis).
- It is reasoning knowledge (rules, resolution steps, classification criteria), not output layout.

## Put it in shared/ instead when

- Two or more skills use it. Move it to `shared/` and reference it from each skill; never copy it.
  - `shared/references/` - cross-skill rules: evidence labels, no-fabrication, security, workspace inputs, dependency search, task language (`shared/references/language.md`).
  - `shared/checklists/` - domain checklists read by marker: DB2, CICS, MQ, VSAM.
  - `shared/templates/` - formats every skill emits: `Required next:` and findings.
  - `shared/terminology/` - the mainframe glossary.

## Not here

- File templates (`*.template.md`): only the writer skill, `documentation-generation`, owns a `templates/` folder.
- Worked runs: put them in `examples/`. Examples are illustrative, not rules.

## Rules for each reference file

- One topic, self-contained, 150 lines or fewer. Split it when it grows.
- Backticked paths relative to the repository root (`.github/skills/...` or `shared/...`). No parent-directory (dot-dot) paths and no Markdown links.
- Labels: Confirmed, Inference, Unknown only.
