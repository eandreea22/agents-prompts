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
- Last updated: YYYY-MM-DD

## Summary
<short answer to the request>

## Impact classification
<direct, indirect, potential; each item with reason and label; see
 ../../../skills/impact-analysis/templates/impact.template.md>

## Findings
<significant findings in the finding format; one row or link per
 program or job>

## Sources
<provenance table, one row per analyzed artifact>

## Files
<one row per file created or updated, with purpose and last-updated date>

## Traceability
<traceability chain table, or a link to traceability.md>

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
- Open anomalies: <count of ANO-nnn not Closed or Rejected> (link 07_anomalies.md, or "none logged")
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
<Blocking items only, in the full format; link 06_open_questions.md for all items>
```

## Rules

- Always keep Version history. Append; never rewrite earlier rows.
- Never create empty sections. Omit sections that do not apply (e.g., Findings may be empty on a documentation-only run; skip it).
- Register every created file under Files.
- The title is the change id, program name, or short topic — not boilerplate like "Analysis Document".

See also:
- `../SKILL.md`
- `../references/output-structure.md`
- `../references/provenance.md`
- `../references/required-next-format.md`
- `finding.template.md`
