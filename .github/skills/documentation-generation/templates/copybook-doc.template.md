# Template: per-copybook documentation

Rendered by `documentation-generation` at `copybooks/<MEMBER>.md` under the output root, from evidence produced by `copybook-analysis` (layout) and, when available, `impact-analysis` (dependents). One copybook or DCLGEN per file.

Label every statement; write `Unknown - To be confirmed` for anything not visible in the source. Use the reference blocks from `shared/templates/finding-format.md`.

```markdown
# <MEMBER> (copybook)

## Purpose
<What this copybook defines: record layout(s), DCLGEN host variables,
 constants. One paragraph. From source and comments.>

## Role in the analyzed scope
<Why this copybook is relevant to the current analysis.>

## Record layouts
<For each 01-level record: fields in order with level, PIC, USAGE,
 offset and byte size, and any REDEFINES / OCCURS DEPENDING ON.
 Cite with the Copybook reference block.>

## Standalone items
<77-level items if present.>

## Condition names (88)
<Enumerated values per parent field.>

## Nested COPY
<COPY statements inside this copybook, each with src:n. Omit if none.>

## Included by
<ONLY when impact-analysis evidence exists in this run: programs found
 that COPY this member, each with file and src:n, class and label. State:
 "Programs outside the workspace are not analyzed." Otherwise omit this
 section entirely.>

## Impact of change
<Only when the current task involves a change to this copybook and
 impact-analysis evidence exists: fields safe to extend vs. unsafe to
 modify, and which including programs need rebuild.>

## Observations and risks
<Significant findings in the five-field format.>

## Missing dependencies
<Nested copybooks or related artifacts not in the workspace.
 Mirror in Required next.>

## Evidence
<Reference blocks for the copybook source and any program sources
 actually read.>

## Confidence
<Overall label + 0-100 score + justification.>

## Review areas
<Items the agent could not establish from the current workspace.>
```

## Rules

- One copybook per file; the file name is the copybook member name.
- `Included by` and `Impact of change` are filled only from impact-analysis evidence; never from copybook-analysis alone. Without that evidence, omit both sections.
- Register in `analysis-index.md` under Files.
- Write paths as backticked text relative to the output root; no Markdown links.

See also:
- `.github/skills/copybook-analysis/references/layout-rules.md`
- `.github/skills/documentation-generation/references/provenance.md`
- `shared/templates/finding-format.md`
