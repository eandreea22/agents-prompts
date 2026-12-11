# Copilot test results

Where per-scenario results are recorded. The December 2026 test confirmed the set worked but
recorded nothing per scenario, so no behaviour in this repository is `Confirmed` today. This
file is how that gets fixed: one row per run, with the evidence.

**Pass criteria are not repeated here.** They live once, in `ADDING-A-SKILL.md#test-scenarios`,
with the expected findings in `samples/README.md` sections 3, 4 and 7. Copying them into a
second file is how the scenarios drifted from `samples/` in the first place.

Result vocabulary, deliberately narrow:

| Result | Means |
|---|---|
| `Not run` | No run yet. The starting value of every row. |
| `Pass` | Every "Expected" item held and no "Negative check" item occurred, in a real run. |
| `Partial` | Expected items held, but something in the row was not exercised. Say which. |
| `Fail` | An expected item did not hold, or a negative check occurred. Say which. |

`Pass` means observed in a run, not read in the files. A row left `Not run` is `Unknown`, and
the behaviour it covers stays `Inference` wherever the docs claim it.

## Run environment

Fill this once per run session; a result is meaningless without it.

- Date:
- Run by:
- VS Code version:
- Copilot Chat version:
- `chat.useAgentSkills`: on | off  (both are worth a pass: off exercises the router fallback)
- Workspace trusted: yes | no
- Workspace roots: `agents-prompts/` and the analysis folder used
- Analysis folder, rows 1 to 12: a copy of `samples/` made outside this repository, without its `README.md` and without `retro-docs/`
- Analysis folder, rows 13 and 14: a second copy holding only `retro-docs/docs-in/`. Never mix the two: the French documents contradict what the code rows expect to be Unknown
- Analysis folder, the retro code phases: a third copy holding only `retro-app/`. Never copy `retro-app-key/` into any analysis folder

## Results

Row numbers follow `ADDING-A-SKILL.md#test-scenarios`, top to bottom. New rows are appended at the end so earlier numbers never change.

### Block 1 - read-only. Independent; a fresh chat each.

| # | Scenario | Result | Evidence or defect |
|---|---|---|---|
| 1 | `cobol-analysis` - CUSTBAT | Not run | |
| 2 | `cobol-analysis` - CUSTDB2, DB2 checklist | Not run | |
| 3 | `copybook-analysis` - CUSTREC offsets | Not run | |
| 4 | `jcl-analysis` - CUSTJOB steps | Not run | |
| 5 | `impact-analysis` - who includes CUSTREC, and widening it | Not run | |
| 6 | `test-planning` - `/plan-tests` on the widening | Not run | |

### Block 2 - the writer. Each needs its Block 1 evidence in the same chat.

| # | Scenario | Result | Evidence or defect |
|---|---|---|---|
| 7 | `/generate-documentation CUSTBAT` | Not run | |
| 8 | Answered question clears and becomes a `REQ-` | Not run | |
| 9 | `/generate-ctd CUSTBAT`, then depth on CUSTBAT | Not run | |
| 10 | `lang: fr` - prose French, markers English | Not run | |

### Block 3 - JCL rules. New in `8d9728e`; never run. Needs row 4 in the same chat.

| # | Scenario | Result | Evidence or defect |
|---|---|---|---|
| 11 | `jcl-analysis` proposes a rule, stores nothing | Not run | |
| 12 | `Confirm rule <ID>` appends exactly one entry | Not run | |

Row 11 producing **no** proposal is a `Pass`, not a `Fail`: the copy of `samples/` holds two JCL
members, so the two-independent-members evidence bar may simply hold. Record it as
`Pass` with "no candidate cleared the bar" and reach row 12 by stating a convention yourself,
which counts as a named statement under the bar.

### Block 4 - document consolidation. New in Part A; never run. Use `samples/retro-docs/docs-in/`, not the code samples.

| # | Scenario | Result | Evidence or defect |
|---|---|---|---|
| 13 | `/consolidate-documents`: intake, stops at checkpoint 1 | Not run | |
| 14 | After answering the questions: consolidation, then check | Not run | |

Rows 13 and 14 also settle routing between the writer and `knowledge-consolidation`, which has
never been tested with seven skills. Record any wrong first pick under Observations.

### Block 5 - the retro code phases. New in Part B; never run. Use the retro-app copy, except row 15.

| # | Scenario | Result | Evidence or defect |
|---|---|---|---|
| 15 | `trace-dependencies` interactive, CUSTJOB, three hops (code copy of `samples/`) | Not run | |
| 16 | `/retro-start`: scope and inventory, stops at the review | Not run | |
| 17 | `/retro-continue`: extraction batches, then reverse | Not run | |
| 18 | `/retro-status` writes nothing | Not run | |
| 19 | Routing: explain a program, who uses a copybook, what a job ultimately uses | Not run | |

After rows 16 and 17, the output set can be checked with `samples/retro-app-key/validate_set.py` (needs Python); see `samples/README.md` section 9.

## After a run

- `git status` in this repository must show only
  `.github/skills/jcl-analysis/references/jcl-local-rules.md`, and only if row 12 ran. Anything
  else written inside this repository is a defect: record it and report it.
- Remove the row 12 test entry before pushing. Static check 10 flags it, and a test entry
  belongs in the in-company copy no more than a real one belongs here.

## Observations worth keeping

Anything that is not a pass or a fail: routing that worked but took two tries, a skill that
answered well in a shape the docs do not describe, wording that misled. These are what the next
change should fix.
