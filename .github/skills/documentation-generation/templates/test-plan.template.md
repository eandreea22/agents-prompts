# Template: test plan

Rendered by `documentation-generation` at `tests/test-plan.md` under the output root, from `test-planning` evidence. One plan per change or subject. Written only when test planning produced content.

Label every statement; write `Unknown - To be confirmed` for anything the evidence does not establish. Never invent a dataset, record, return code or result, and never state that a test was run. Use the reference blocks from `shared/templates/finding-format.md`.

```markdown
# Test plan: <subject>

## Subject and change
<What is tested, and what the development changes. One short paragraph from
 the request and from cited sources. Label each statement. A change that was
 never established is not guessed here: `test-planning` asks first.>

## Components to test
| # | Component | Type | Why it needs testing | Label |
|---|---|---|---|---|
| 1 | ZZBILL01 | COBOL program | MOVEs the widened CUST-STATUS at src:118 | Confirmed |
| 2 | ZZCUST01 | Copybook | Layout changed; every including program recompiles | Confirmed |
| 3 | ZZREPT02 | COBOL program | Includes ZZCUST01; reads the field only | Inference (75) |
| 4 | ZZBILJOB | JCL job | Runs ZZBILL01; step sequence unchanged | Confirmed |

## Scenarios
| ID | Component | Scenario | Type | Condition | What to verify | How observed | Label |
|---|---|---|---|---|---|---|---|
| TC-01 | ZZBILL01 | Two-character status processed | positive | normal | Status written unchanged to the output record | Output record field CUST-STATUS | Confirmed |
| TC-02 | ZZBILL01 | Status value not in the 88 list | negative | exceptional | The handled error path is taken, not a fall-through | Message and return code the program sets | Confirmed |
| TC-03 | ZZBILL01 | Last record of the input file | positive | boundary | End-of-file handling and totals | Totals written at close | Inference (70) |

## Dependencies covered
<Which called programs, copybook layouts, DD-to-dataset mappings, DB2 tables
 and queues the scenarios exercise, each as a condition a case must trigger,
 each cited. Taken from `impact-analysis` evidence; reverse lookups are never
 re-derived here. A dependency with no impact analysis is
 `Unknown (not analyzed)` with a `Required next:` item.>

## Coverage and out of scope
<Which components and conditions the scenarios cover. What is deliberately
 out of scope and why; out of scope is stated as plainly as in scope.>

## Gaps
<`Required next:` items in the format of `shared/templates/required-next-format.md`,
 Blocking before Non-blocking. One item per component, dependency or data
 condition that could not be established.>

## Confidence
<Overall label + 0-100 score + justification for the plan as a whole.>
```

Example values are synthetic and illustrate shape only.

## Rules

- One row per component; one row per scenario.
- `Type` is exactly `positive` or `negative`. `Condition` is exactly `normal`, `boundary`, or `exceptional`.
- `What to verify` and `How observed` are both mandatory: a scenario nobody can observe is not a test. Name the file, field, return code, table row or message.
- Scenario IDs are `TC-nn`, assigned once and never renumbered or reused. The matching case in `tests/test-cases.md` carries the same ID.
- Only conditions the code or the JCL actually handles are listed as testable; anything else is `Unknown` plus a `Required next:` item.
- No result column and no pass/fail anywhere: results live in `tests/test-cases.md` and are the tester's to fill.
- Register the file in `analysis-index.md` under Files.
- Write paths as backticked text relative to the output root; no Markdown links.

See also:
- `.github/skills/test-planning/references/test-scenarios.md`
- `.github/skills/documentation-generation/templates/test-case.template.md`
- `.github/skills/documentation-generation/references/output-structure.md`
- `shared/templates/finding-format.md`
- `shared/templates/required-next-format.md`
