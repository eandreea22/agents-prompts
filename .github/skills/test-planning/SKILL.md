---
name: test-planning
description: "Use when the user asks which unit tests to run, how to prepare test data or test input files, or for a test plan or test cases for a program, job, copybook or change: scenarios, positive and negative cases, normal, boundary and exceptional conditions, the dependencies a test must cover, and what to verify in each test. Read-only; answers in chat. Do not use for writing the test files (use documentation-generation), for who uses an artifact or what a change affects (use impact-analysis), or for explaining one artifact (use cobol-analysis, copybook-analysis, jcl-analysis)."
---

# Skill: test-planning

## Purpose

Derive a unit-test plan from evidence already established: which components need testing, which scenarios cover them, what each test must verify, and which data conditions it requires.
Read-only: answers in chat and writes no files.
Consumes what the analysis skills established; it does not re-derive reverse lookups (`impact-analysis` owns them) and does not explain an artifact in depth.

## Inputs

Read `shared/references/workspace-inputs.md` for where sources live, how to type a member by content, and how to report search coverage.
Work from what the analysis skills established. Where that evidence is missing, say so rather than guessing: a scenario without evidence is `Unknown`, not an assumption.

## Steps

1. **Establish the subject and the change.** Name the program, copybook, job or change request under test and state in one or two sentences what the development changes. If the change is not established, ask once and stop.
2. **Identify the components to test.** The changed artifacts, plus those whose behaviour depends on them. For dependencies, use what `impact-analysis` established; do not re-run reverse lookups. If no impact analysis exists, list the dependencies as `Unknown (not analyzed)` and raise a `Required next:` item.
3. **Derive the scenarios.** Read `.github/skills/test-planning/references/test-scenarios.md` and derive, per component, the positive and the negative case plus the normal, boundary and exceptional conditions. If the component uses DB2, CICS, MQ or VSAM, read the matching `shared/checklists/<domain>.md` for the conditions worth testing.
4. **State what to verify.** For each scenario, the expected behaviour and how the result can be observed: which file, field, return code, table row or message.
5. **Recommend test data.** Read `.github/skills/test-planning/references/test-data-rules.md` and express every requirement as a data condition, with candidate existing data cited or marked `Unknown - To be confirmed`.
6. **If file-based testing applies** (the subject reads or writes files, or the user asks about test input files), state the input files needed, their structure and record layout, the values each scenario requires, and the expected outputs. Cite the copybook or JCL the layout comes from; an unresolved layout is `Unknown`.
7. **Summarise coverage.** Which components and conditions are covered, and what is deliberately out of scope and why. Label every claim per `shared/references/evidence-rules.md` and collect every gap per `shared/templates/required-next-format.md`.

## Stop and ask points

- The change is not established: ask once what the development changes, then stop.
- A dependency cannot be resolved and its behaviour would change the plan: name it and ask whether to plan without it.
- The user asks for something only a live environment can supply (actual dataset contents, record counts, volumes, a test result): say so and ask what the environment can provide.

## Output

Answer in chat, in this order:

1. Subject and change, in one or two sentences.
2. Components to test: artifact, type, why it is in scope, label.
3. Scenario table: ID, component, scenario, type (positive/negative), condition (normal/boundary/exceptional), what to verify, how observed, label.
4. Dependencies the tests must cover, each with its source (impact analysis, source read, or `Unknown`).
5. Test data recommendations per scenario: required condition, candidate existing data (cited) or `Unknown - To be confirmed`, reuse or create.
6. Input and expected output files, when file-based testing is in scope.
7. Coverage summary and what is out of scope.
8. `Required next:` (minimum format when no files are written).
9. Last line: `Suggested next: documentation-generation - write the test plan and cases under tests/`.

## References

Read on demand:

- `.github/skills/test-planning/references/test-scenarios.md`: scenario derivation and the dependency conditions a test must exercise.
- `.github/skills/test-planning/references/test-data-rules.md`: data conditions, where to look, reuse versus create, unsuitable data.
- `.github/skills/test-planning/examples/example-01-unit-test-plan.md`: worked example.
- `shared/references/workspace-inputs.md`: always, when locating the subject or its evidence.
- `shared/references/evidence-rules.md`: always, before labelling claims.
- `shared/references/no-fabrication.md`: always.
- `shared/templates/required-next-format.md`: before writing `Required next:`.
- `shared/templates/finding-format.md`: when a scenario rests on a specific source line.
- `shared/checklists/db2.md`, `shared/checklists/cics.md`, `shared/checklists/mq.md`, `shared/checklists/vsam.md`: when the component uses that domain.

## Hard constraints

- Read-only: never create, edit or delete files. Suggest `documentation-generation` when the user wants the plan written.
- Never invent datasets, members, records, DB2 rows, volumes, return codes, abend codes or environment names. Every concrete name is cited from the workspace or written `Unknown - To be confirmed` with a `Required next:` item.
- Never claim a test was run, passed or failed, and never report an expected result as an observed one. `Actual result` and `Status` belong to the tester and are never filled in here.
- List a condition as testable only when the code or the JCL actually handles it; anything else is `Unknown` with a `Required next:` item.
- Do not re-derive reverse lookups or reclassify impact; use what `impact-analysis` established.
- Use only the labels Confirmed, Inference and Unknown (0-100 confidence on Inference).
- Do not run another skill; end with `Suggested next:`.
