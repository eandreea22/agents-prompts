# Template: test cases

Rendered by `documentation-generation` at `tests/test-cases.md` under the output root, from `test-planning` evidence. One block per case, one file per plan; each case carries the `TC-nn` ID of its scenario in `tests/test-plan.md`.

Nine fields per case, in this order, always all nine. `Actual result` and `Status` are written empty and stay empty: they belong to the tester, and nothing in this repository ever fills them. Write `Unknown - To be confirmed` for anything the evidence does not establish; never invent a dataset, record, value or return code.

```markdown
# Test cases: <subject>

Plan: `tests/test-plan.md`. Data preparation: `tests/test-data.md`.
`Actual result` and `Status` are filled in by the tester after execution.

## TC-01 - <short title>

- **Test case ID:** TC-01
- **Objective:** <what this case proves, in one sentence, readable by a
  non-technical reader>
- **Preconditions:** <state required before execution: data in place, job or
  region available, prior step run. Each item cited or `Unknown - To be confirmed`.>
- **Input data:** <the conditions the data must satisfy, per
  `tests/test-data.md`. Conditions, never invented values or dataset names.>
- **Execution steps:**
  1. <step a tester can follow without reading the code>
  2. <step>
- **Expected result:** <the observable outcome: which file, field, return code,
  table row or message, and what it must contain. Labelled.>
- **Actual result:**
- **Status:**
- **Comments:** <observations, references, or left empty>

## TC-02 - <short title>

<Same nine fields. Repeat per case.>
```

Example IDs and titles are synthetic and illustrate shape only.

## Rules

- Exactly these nine field names, spelled as above, in this order: `Test case ID`, `Objective`, `Preconditions`, `Input data`, `Execution steps`, `Expected result`, `Actual result`, `Status`, `Comments`. Field names stay English in every task language.
- `Actual result` and `Status` are rendered as empty fields. Never pre-filled, never `N/A`, never a predicted value, and never `Not validated in the current environment.` either: that phrase reports on a run, and this file is written before any run.
- The tester fills `Status` with one of the existing status terms where it applies - `Tested` or `Production validated` - or leaves it empty while the case is pending. `Implemented`, `Reviewed` and `Compiled` describe the code, not a case, and are not used here.
- One case per scenario in `tests/test-plan.md`, same `TC-nn` ID. A case with no scenario is not written; a scenario with no case is a `Required next:` item.
- `Expected result` must be observable by the tester. If the evidence does not establish what is observable, the case is not written: the gap goes to `Required next:` in `tests/test-plan.md`.
- Never state or imply that a case passed, failed or was executed.
- Register the file in `analysis-index.md` under Files.
- Write paths as backticked text relative to the output root; no Markdown links.

See also:
- `.github/skills/documentation-generation/templates/test-plan.template.md`
- `.github/skills/documentation-generation/templates/test-data-prep.template.md`
- `.github/skills/test-planning/references/test-scenarios.md`
- `shared/references/no-fabrication.md`
