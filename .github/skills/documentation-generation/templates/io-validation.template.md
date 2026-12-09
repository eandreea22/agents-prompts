# Template: input / output file validation

Rendered by `documentation-generation` at `tests/io-validation.md` under the output root, from `test-planning` evidence. Written **only when file-based testing is in scope**; otherwise the file is not created.

Structures and layouts are cited from the copybook or the program, never reconstructed. Every concrete file or dataset name is cited or `Unknown - To be confirmed` with a `Required next:` item.

```markdown
# Input and output file validation: <subject>

Plan: `tests/test-plan.md`. Data conditions: `tests/test-data.md`.

## Input files
| # | File / DD | Structure | Record layout | How to prepare | Label |
|---|---|---|---|---|---|
| 1 | CUSTIN | Sequential, fixed length | `copybooks/ZZCUST01.md` | Copy a non-production sample, then set the fields below | Confirmed |
| 2 | PARMIN | Control card, one line | Unknown - To be confirmed | Unknown - To be confirmed | Unknown |

<DD names and layouts are cited from the JCL and the program. A DD whose
 dataset is resolved only at run time is `Dynamic-unknown`, not a guess.>

## Values required per case
| Case | File / DD | Field | Required condition | Label |
|---|---|---|---|---|
| TC-01 | CUSTIN | CUST-STATUS | A valid two-character value from the 88 list | Confirmed |
| TC-02 | CUSTIN | CUST-STATUS | A two-character value outside the 88 list | Confirmed |

<Conditions, never invented literals. A value the tester must choose is a
 condition plus the field's PIC, cited from the copybook.>

## Expected output files
| # | File / DD | Produced by | Content expected | Label |
|---|---|---|---|---|
| 1 | CUSTOUT | ZZBILL01 | One record per accepted input record | Confirmed |
| 2 | ERRRPT | ZZBILL01 | One line per rejected record, with the handled reason | Inference (70) |

## Field-by-field validation
| Case | Output file | Field | Expected content | How observed | Label |
|---|---|---|---|---|---|
| TC-01 | CUSTOUT | CUST-STATUS | The input value, unchanged and not truncated | Compare the field against the input record | Confirmed |
| TC-02 | ERRRPT | Reason text | The message the program sets on the handled path | Read the report line for the key | Confirmed |

<One row per field a case must check. A field whose expected content cannot
 be established from the source is `Unknown - To be confirmed` plus a
 `Required next:` item, not an assumption.>

## Gaps
<`Required next:` items for every layout, DD mapping or expected content left
 unresolved, in the format of `shared/templates/required-next-format.md`.>
```

Example names and values are synthetic and illustrate shape only.

## Rules

- Created only when file-based testing is in scope; never an empty or placeholder file.
- Case IDs are the `TC-nn` IDs of `tests/test-plan.md`; no new numbering.
- Record layouts are cited: name `copybooks/<MEMBER>.md` when that page exists, otherwise the copybook plus `src:<n>`, otherwise `Unknown - To be confirmed`.
- Never invent a dataset name, a DSN, a record count, a block size or a volume. Never state that a file exists in any environment.
- No actual-result or pass/fail column: observed results belong to `Actual result` in `tests/test-cases.md`, filled in by the tester.
- Register the file in `analysis-index.md` under Files.
- Write paths as backticked text relative to the output root; no Markdown links.

See also:
- `.github/skills/documentation-generation/templates/test-data-prep.template.md`
- `.github/skills/documentation-generation/templates/test-case.template.md`
- `.github/skills/jcl-analysis/references/dataset-tracking.md`
- `shared/references/dependency-search.md`
- `shared/references/no-fabrication.md`
