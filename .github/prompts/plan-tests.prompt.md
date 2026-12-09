---
name: plan-tests
description: Derive the unit tests for a program, job, copybook or change - scenarios, what to verify, and the data each needs - then write the plan under tests/.
argument-hint: Subject to test (program, copybook, job, change id) or a change description [lang: en|fr]
agent: orchestrator
tools: ['read', 'search', 'edit', 'todo']
---

Derive the test plan for the subject with the [test-planning](../skills/test-planning/SKILL.md) skill, then write the results.

Writes files: yes

## Input

- Subject is the text after `/plan-tests`: a program id, copybook, job name, change id, or a change description.
- If empty, ask one question: which program, job, copybook or change the tests cover.
- A trailing `lang: en|fr`, or a `Task language:` statement, sets the task language; default English. It is not part of the subject.

## Pipeline (declared)

1. Establish the subject, what the development changes, and the output root. Ask one question when the change is not established.
2. Reuse what an existing analysis set already establishes; gather only the missing evidence, one read-only skill per artifact or question:
   - COBOL program: `.github/skills/cobol-analysis/SKILL.md`
   - Copybook or DCLGEN: `.github/skills/copybook-analysis/SKILL.md`
   - JCL job or PROC: `.github/skills/jcl-analysis/SKILL.md`
   - Dependencies and reverse lookups: `.github/skills/impact-analysis/SKILL.md`
3. Run `.github/skills/test-planning/SKILL.md`: the components to test, the scenarios positive and negative over normal, boundary and exceptional conditions, what to verify and how it is observed, and the data each scenario requires.
4. Then run `.github/skills/documentation-generation/SKILL.md` with that plan to write `tests/test-plan.md`, `tests/test-cases.md` and `tests/test-data.md`, plus `tests/io-validation.md` when file-based testing is in scope, and register each in the index.
5. Do not run other skills unprompted; name them under `Suggested next:`.

## Final answer

Start with the output root path. Then, in this order:

1. **Planned:** the subject, the change, and the components in scope.
2. **Files written:** created or updated files.
3. **Coverage:** one line, `N scenarios over M components (details in tests/test-plan.md)`, plus what is out of scope.
4. **Validation:** `Not validated in the current environment.` No test is run here, and `Actual result` and `Status` stay empty for the tester.
5. **Overall confidence:** label and 0-100 score with a one-line justification.
6. **`Required next:`** per `shared/templates/required-next-format.md`, Blocking first.

Per-scenario detail stays in the files.
