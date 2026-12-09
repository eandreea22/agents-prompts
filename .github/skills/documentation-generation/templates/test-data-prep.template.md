# Template: test data preparation

Rendered by `documentation-generation` at `tests/test-data.md` under the output root, from `test-planning` evidence. One row per case in `tests/test-plan.md`, same `TC-nn` IDs.

Data is described as conditions, never as invented values. Every concrete dataset, member or table name is either cited from the workspace or written `Unknown - To be confirmed` with a `Required next:` item. Never state a record count, a volume, or that a dataset exists.

```markdown
# Test data: <subject>

Plan: `tests/test-plan.md`. Cases: `tests/test-cases.md`.

## Required conditions per case
| Case | Component | Required data condition | Candidate existing data | Citation | Reuse or create | Label |
|---|---|---|---|---|---|---|
| TC-01 | ZZBILL01 | A customer record whose status field holds a valid two-character value | Sample input member read in this run | src:12 | reuse | Confirmed |
| TC-02 | ZZBILL01 | A customer record whose status value is outside the 88 list | None found in the workspace | Unknown - To be confirmed | create | Unknown |
| TC-03 | ZZBILL01 | An input file whose last record closes the batch | Unknown - To be confirmed | Unknown - To be confirmed | create | Unknown |

## How to prepare
### TC-01
<Where to look first and what to do: which workspace folder, sample file,
 test JCL or converted document. A dataset named only in JCL is a name, not
 evidence of content. Then what to change in a copy, field by field, so the
 condition holds. Never a production dataset, never a production extract.>

### TC-02
<As above, per case. Omit a case only when its condition is already covered
 by another case; say which.>

## Reuse versus create
<Reuse when the condition is already present in data that is not
 production-derived and whose layout matches the current copybook. Create
 when the condition is absent, the layout is stale, or the data would be
 inappropriate. State the choice per case in the table above.>

## What makes data unsuitable
<Production-derived or personal data; a layout that predates the copybook
 change; incomplete or truncated records; a key that already exists in the
 target; data whose condition cannot be verified before the run. Each
 exclusion applies to named cases.>

## Gaps
<`Required next:` items for every condition with no candidate data and every
 name left `Unknown - To be confirmed`, in the format of
 `shared/templates/required-next-format.md`.>
```

Example values are synthetic and illustrate shape only.

## Rules

- `Reuse or create` is exactly `reuse` or `create`.
- `Citation` is `src:<n>`, `md:<n>`, an explicit user statement, or `Unknown - To be confirmed`. A name with no citation is never written as if it existed.
- No invented dataset, member, table, queue or volume names, and no record counts: `shared/references/no-fabrication.md` applies in full.
- Personal and production data: follow `shared/references/security.md`. A condition is never satisfied by pointing at production.
- One row per case; a case with no data condition is still listed, with the condition stated as `None required`.
- Register the file in `analysis-index.md` under Files.
- Write paths as backticked text relative to the output root; no Markdown links.

See also:
- `.github/skills/test-planning/references/test-data-rules.md`
- `.github/skills/documentation-generation/templates/io-validation.template.md`
- `shared/references/no-fabrication.md`
- `shared/references/security.md`
- `shared/templates/required-next-format.md`
