# test-planning reference: scenario derivation

Read by `.github/skills/test-planning/SKILL.md`. How to turn an established change into scenarios. Labels follow `shared/references/evidence-rules.md`; gaps follow `shared/templates/required-next-format.md`.

## Unit of derivation

Derive scenarios per changed field, rule, paragraph or step, then per component. One scenario covers one condition; do not merge two conditions into one row.

For each unit, derive four kinds:

| Kind | What it covers |
|---|---|
| Positive | The condition holds and the expected processing happens. |
| Negative | The condition is violated and the handled rejection, error path or skip happens. |
| Boundary | The edges of the accepted range. |
| Exceptional | The handled failure paths outside normal processing. |

## Boundary conditions to consider

- Field length at its minimum and maximum, and one byte over, where the layout or an edit rule allows it to be exceeded.
- Numeric limits: zero, the lowest and highest accepted value, sign change, maximum digits for the `PIC`.
- First record, last record, single record, empty input.
- `OCCURS` tables at zero, one, the declared maximum, and the maximum occurrences of `OCCURS DEPENDING ON`.
- A key at the first and last position in the file or table.
- Date and period edges only where the code tests them.

## Exceptional conditions to consider

- Missing or empty input file; file not available to open.
- Unreadable or malformed record; a record shorter or longer than the layout.
- Duplicate key, key not found, sequence error.
- Numeric overflow, truncation on `MOVE`, division by zero where `ON SIZE ERROR` or an equivalent test exists.
- Non-zero return codes the caller sets or the job tests, and the abend paths the program takes.
- DB2 `SQLCODE` paths the code actually handles (for example a not-found path, a duplicate path, an error path routed to the error paragraph).
- Job-level conditions the JCL tests: `COND`, `IF`, a step bypassed, a restart point.

## Only handled conditions are testable

A condition is listed as testable only when the code or the JCL actually handles it, evidenced in the source read:

- Handled and evidenced: a scenario, labelled `Confirmed` with the citation.
- Reasoned from the layout or an edit rule but not seen handled: a scenario labelled `Inference` with a score and the reasoning.
- Not handled, or the source is not in the workspace: no scenario. Record it as `Unknown` with a `Required next:` item naming what is needed to decide.

Never list a condition because it is usual for this kind of program. Absence of a handler is itself worth reporting, as a gap, not as a passing scenario.

## What to verify, and how it is observed

Every scenario states both:

- **What to verify:** the expected behaviour in one line, expressed against the evidence (a field value, a record written or not written, a path taken, a code set).
- **How observed:** where the tester can see it. Pick from what the artifact really produces: an output file and the field inside it, a report line, a field in a record, a `RETURN-CODE` or step return code, a DB2 table row, a message in the job log or an error record.

If a behaviour cannot be observed from anything the artifact produces, say so and raise a `Required next:` item instead of inventing an observation point.

## Dependencies a test must cover

Take the dependency list from what `impact-analysis` established; do not re-derive it. Turn each dependency into a condition a test exercises, cited:

| Dependency | Condition to exercise |
|---|---|
| Called program | Each call site: the normal return, and every return code or error path the caller tests. |
| Copybook layout change | Every field whose length, type or position changed, in each program that references it; and a program that only includes it, to confirm the recompile is clean. |
| DD-to-dataset mapping | Each DD the step needs: present, empty, and absent where the program or the JCL handles it. |
| DB2 table or view | Each access path: the rows selected, the update applied, and each handled `SQLCODE`. |
| Queue or interface | Message present, message absent, and the handled error reply. |
| PROC or job step | The step's own return code and the condition that bypasses it. |

A dependency whose behaviour is not established is listed with the plan as `Unknown (not analyzed)` plus a `Required next:` item; it is never silently dropped from coverage.

## Scenario identity and coverage

- Give each scenario a short stable ID in a single `TC-nn` series, assigned once and never renumbered or reused, so the data recommendations and the written test case in `tests/test-cases.md` carry the same ID.
- Close with coverage: which components and which of the four kinds are covered per component, and what is deliberately out of scope with the reason.
- A component with no scenario at all is a gap, not an omission: state why and raise a `Required next:` item.

## Hard constraints

- No scenario asserts a result: it states what to verify, never what happened.
- Never invent a return code, `SQLCODE`, message, record or dataset to make a scenario concrete; cite it or mark it `Unknown - To be confirmed`.
- Do not propose scenarios that need a live environment without saying so.
