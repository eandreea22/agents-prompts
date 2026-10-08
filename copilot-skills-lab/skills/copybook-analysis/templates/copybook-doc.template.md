# Template: per-copybook documentation

Variant of the per-program template. Produced by `copybook-analysis` (via `documentation-generation`) at `programs/<MEMBER>.md` (same folder; the file name is the copybook member).

```markdown
# <MEMBER> (copybook)

## Purpose
<What this copybook defines: record layout(s), paragraphs, constants.
 One paragraph. From source and comments.>

## Role in the analyzed scope
<Why this copybook is relevant to the current analysis.>

## Record layouts
<For each 01-level record: fields in order with PIC, byte widths,
 and any REDEFINES / OCCURS DEPENDING ON. Cite with the Copybook
 reference block.>

## Standalone items
<77-level items if present.>

## Condition names (88)
<Enumerated values per parent field.>

## Dependents (if inferable)
<Programs in the workspace that COPY this copybook. Classify each
 as direct/indirect/potential with reason and label. State:
 "Dependents outside the workspace are not analyzed.">

## Impact of change
<General impact statements for proposed changes to this copybook:
 which dependents would need rebuild, which fields are safe to
 extend vs. unsafe to modify. Only include when the current task
 involves a copybook change.>

## Observations and risks
<Significant findings in the five-field format.>

## Missing dependencies
<Dependent programs not available in the workspace. Mirror in Required next.>

## Evidence
<Reference blocks for the copybook source and any program sources
 actually read to establish dependents.>

## Confidence
<Overall label + 0-100 score + justification.>

## Review areas
<Items the agent could not establish from the current workspace.>
```

## Rules

- One copybook per file.
- The file name is the copybook member name.
- Register in the parent `analysis-index.md` under Files written.
- A copybook file lives in the same `programs/` folder as program files; both are per-member documentation.

See also:
- `../SKILL.md`
- `../references/layout-rules.md`
- `../references/dependent-tracking.md`
- `../../../shared/templates/finding-format.md`
