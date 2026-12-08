# Template: analysis-index.md

The index file for any analysis output. Produced by `documentation-generation`. Lives at the root of the output folder.

Non-project mode:

```markdown
# Analysis: <title>

## Request and scope
<request as understood; in scope; out of scope>

## Mode and status
- Mode: full | partial (reason; partial lowers overall confidence, lists missing artifacts, avoids strong conclusions)
- Overall confidence: <label> (<0-100>) — <justification>
- Language: en | fr
- Last updated: YYYY-MM-DD

## Summary
<short answer to the request>

## Impact classification
<direct, indirect, potential; each item with reason and label. Render with
 `.github/skills/documentation-generation/templates/impact.template.md`.
 On overflow, a one-line summary pointing to `impact.md`.>

## Findings
<significant findings in the finding format; one row per program,
 copybook or job, naming its file (`programs/<MEMBER>.md`,
 `copybooks/<MEMBER>.md`, `jobs/<JOB>.md`) when one exists>

## Sources
<provenance table, one row per analyzed artifact>

## Files
<one row per file created or updated, with purpose and last-updated date>

## Traceability
<traceability chain table, or a one-line pointer to `traceability.md`>

## Required next
<mirror of the chat "Required next:" block, Blocking first>

## Version history
| Date | Reason | Files | Summary |
|---|---|---|---|
```

## Project-mode additions

Append to the top:

```markdown
- Set type: project
- Phase: <Analysis | Development | Testing | Closed>
```

The Files section becomes:

```markdown
## Files
| File | Purpose | Last updated |
|---|---|---|
| analysis-index.md | This file | 2026-10-08 |
| 01_overview.md | Objective, scope, phase, mode | 2026-10-08 |
| 02_analysis.md | Requirements, impact, findings, sources, traceability | 2026-10-08 |
...
```

The Required next section becomes:

```markdown
## Required next
<Blocking items only, in the full format; point to `06_open_questions.md` for all items>
```

## Rules

- `Language:` records the task language stated by the user (`en` default). On an update run the recorded value wins unless the user restates it. Narrative prose follows it; headings, table headers, field names, labels and fixed phrases stay English. See `shared/references/language.md`.
- `## Required next` holds only items with `Status: Open`. A resolved item moves verbatim to `resolved-questions.md`; see `shared/templates/required-next-format.md`.
- Always keep Version history. Append; never rewrite earlier rows.
- Never create empty sections. Omit sections that do not apply (e.g., Findings may be empty on a documentation-only run; skip it).
- Register every created file under Files.
- The title is the change id, program name, or short topic — not boilerplate like "Analysis Document".

- Write paths as backticked text relative to the output root; no Markdown links.

See also:
- `.github/skills/documentation-generation/references/output-structure.md`
- `.github/skills/documentation-generation/references/provenance.md`
- `shared/templates/required-next-format.md`
- `shared/templates/finding-format.md`
