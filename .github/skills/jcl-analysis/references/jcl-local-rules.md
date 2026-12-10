# jcl-analysis - reference: local JCL rules

The company JCL rules store. Read when analysing a job, for the categories the job touches.
Only entries with `Status: Validated` guide analysis; a `Validated` rule supports `Inference`
at most, never `Confirmed`. The protocol for proposing, confirming, superseding and labelling
is in `shared/references/jcl-rule-proposals.md`. IBM and vendor semantics belong in
`.github/skills/jcl-analysis/references/jcl-rules.md`, never here.

**This file holds internal company conventions.** It ships empty and is filled only inside the
company: entries are added to the in-company copy and never pushed back to an outside remote.
Never put credentials, host names, user IDs, IP addresses or personal data in an entry: a rule
is a convention, not configuration. See `shared/references/security.md`.

## Categories

| Prefix | Category | Covers |
|---|---|---|
| `STR` | Structure and conventions | JOB card, step naming, member layout, comment blocks |
| `UTL` | Utilities | Which utility is sanctioned for which task, and how it is invoked |
| `DSN` | Dataset and file handling | Naming, qualifiers, GDG practice, retention, catalog |
| `IO` | Input/output definitions | DD conventions, DCB and attribute defaults, SYSOUT practice |
| `EXE` | Execution parameters | REGION, TIME, CLASS, PARM conventions, symbolics |
| `ERR` | Error handling and return codes | Accepted return codes, COND and IF practice, abend policy |
| `DEP` | Job dependencies and scheduling | Predecessors, triggers, calendars, restart practice |

## How to add an entry

Two ways, same result. Either way, **append**: never edit, reorder or delete an entry that is
already here, and never renumber an ID.

1. **By hand.** Copy the template below, fill every mandatory field, paste it under its
   category heading, and take the next free number in that category.
2. **Ask the AI.** Reply `Confirm rule <ID>` to a proposal block. `documentation-generation`
   then appends exactly that entry and changes nothing else in this file.

Template, to copy. Delete no field; an unknown mandatory value is `To be confirmed`:

```text
### JCLR-XXX-nnn

- Category: <one of the categories above>
- Status: Validated
- Rule: <one imperative sentence>
- Rationale: <why it matters; what breaks without it>
- Source: <JCL: MEMBER, line n | document name | who stated it>
- Validated-by: <person>
- Validated-on: <YYYY-MM-DD>
- Scope: <application, library, job class, or "all batch">
- History: <YYYY-MM-DD> - created - <person>
- Example: <optional, generic; never a real production name>
- Review-by: <optional YYYY-MM-DD>
```

A rule that contradicts an entry already here is not appended: the conflict is reported and
the user resolves it. A change to a `Validated` entry is a new entry whose `Supersedes` names
the old ID, and the old entry becomes `Status: Superseded` with `Superseded-by` set.

## STR - structure and conventions

No entries yet.

## UTL - utilities

No entries yet.

## DSN - dataset and file handling

No entries yet.

## IO - input/output definitions

No entries yet.

## EXE - execution parameters

No entries yet.

## ERR - error handling and return codes

No entries yet.

## DEP - job dependencies and scheduling

No entries yet.

## When this file is empty

With no `Validated` entry in a category, company conventions for that category are
`Unknown (not analyzed)`. Say so and add one Non-blocking `Required next:` item naming the
category; never fill the gap with a guess or with general mainframe practice.

## When it outgrows the budget

References are capped at 150 lines. Past that, split this file into one file per category,
`jcl-local-rules-<prefix>.md`, and read only the categories the job touches. IDs carry their
category, so the split moves entries unchanged.
