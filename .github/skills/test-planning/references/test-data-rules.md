# test-planning reference: test data rules

Read by `.github/skills/test-planning/SKILL.md`. How to recommend test data without inventing any. Labels follow `shared/references/evidence-rules.md`; what may never be invented is in `shared/references/no-fabrication.md`.

## Express data as conditions, never as values

A recommendation says which field must hold which kind of value and which combination triggers the path under test. It does not supply a value that is presented as existing data.

- Correct: "one customer record whose status field holds a two-byte value, and one whose status field holds a single byte, to exercise the widened field on both sides of the change."
- Correct: "a record whose key already exists in the target, to exercise the duplicate-key path."
- Wrong: naming a customer number, an account, a dataset or a table row as if it were present in a real environment.

A literal is acceptable only when it is cited from the workspace (an 88-level value, a table of valid codes in a copybook or document) or is clearly a placeholder the developer fills in. Mark placeholders as such.

## Where to look for suitable existing data

Search the workspace, and state coverage per `shared/references/workspace-inputs.md`:

- Sample or test input files already in the workspace, typed by content, not by folder name.
- Test JCL and overrides: a step whose DD points at a test copy shows which data the job already uses.
- Converted documents: a specification or test dossier may list the conditions an earlier campaign covered.
- Copybooks and DCLGEN: these give the layout and the accepted value sets, not the data.
- A Zowe data-set folder may be listed but its search coverage is `Unknown`; no hit there never means the data does not exist.

A dataset named only in JCL is a name, not evidence of content: the DD-to-dataset mapping tells you the file is read, not what is in it. Never infer the data from the name.

## Reuse or create

| Decide | When |
|---|---|
| Reuse | The required condition is already present in data found in the workspace, the layout matches the current copybook, and the data is not production-derived. |
| Create | The condition is absent, the layout predates the change, the only candidate is production-derived, or the condition must be controlled exactly (a boundary or an exceptional case). |

State the decision per scenario, with the citation that supports "already present" or the reason the condition is absent.

## Conditions that make data unsuitable

Say which of these applies instead of silently discarding a candidate:

- Production-derived data, or data holding personal or otherwise sensitive content; see `shared/references/security.md`.
- A stale layout: the record was built before the copybook change, so field positions no longer match.
- Incomplete records: mandatory fields empty where the program does not handle empty, or a truncated record.
- Data whose key already exists in the target, when the scenario needs an insert to succeed (and the reverse: a unique key, when the scenario needs the duplicate path).
- Data that satisfies two conditions at once, so a failure cannot be attributed to one of them.
- A volume so large that the result cannot be checked record by record.

## Naming concrete data

Every concrete dataset, member, table or file name in the recommendations is either:

- cited from the workspace (the source read, with the file and line), or
- written `Unknown - To be confirmed` with a `Required next:` item saying what is needed and who owns it.

There is no third option. The name of a test copy that does not exist yet is the developer's to choose: state the naming requirement (a test copy, separate from the production dataset), not a name.

## Never state

- A record count, a volume, a size or a number of rows.
- That a dataset, member, table or row exists, unless it was found in the workspace or the user said so.
- The contents of a dataset that was not read.
- That the data was loaded, prepared or verified. Preparation is a recommendation, never a reported status.

## Preparation steps

Where preparation is in scope, describe it as actions the developer performs: copy the candidate file, edit the field that carries the condition, keep the record length from the copybook, and keep one condition per file or per record so a failure is attributable. Name the mechanism only where the workspace shows it (for example an IDCAMS or SORT step already present in test JCL); otherwise leave the mechanism to the developer and say so.
