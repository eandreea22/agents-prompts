# Template: impact classification

Section or stand-alone file. Produced by `impact-analysis` (via `documentation-generation`). Lives in `analysis-index.md`'s Impact classification section, or in a separate `impact.md` if the section would exceed ~80 lines.

```markdown
## Impact classification

| # | Artifact | Type | Class | Reason | Label |
|---|---|---|---|---|---|
| 1 | ZZBILL01 | COBOL program | direct | STATUS field is MOVEd at src:118; widening breaks the move | Confirmed |
| 2 | ZZCUST01 | Copybook | direct | STATUS field widened from X to XX | Confirmed |
| 3 | ZZREPT02 | COBOL program | indirect | Includes ZZCUST01; reads ID and NAME only; recompile needed | Inference (75) |
| 4 | ZZARCH01 | COBOL program | direct | Includes ZZCUST01; performs file I/O against the full record | Confirmed |
| 5 | DB2 CUSTOMER | DB2 table | direct | STATUS column widened in the DDL | Confirmed |
| 6 | ZZBILJOB | JCL job | indirect | Runs ZZBILL01; invocation unchanged | Confirmed |
| 7 | ZZREPJOB | JCL job | potential | May run ZZREPT02; JCL not in workspace | Unknown |

### Direct impact — detail (optional)

<Only when a direct-impact entry needs more than a one-line Reason.
 Use the finding format.>

### Indirect impact — detail (optional)

### Potential impact — gaps (always, when potential rows exist)

<Each `potential` row corresponds to a Required next: entry. Link.>
```

## Rules

- One row per artifact.
- Class is exactly `direct`, `indirect`, or `potential`.
- Label is `Confirmed`, `Inference` (with score), or `Unknown`.
- `Reason` must mention *where* in the artifact the impact lives (paragraph, section, column, step).
- `potential` entries always correspond to a `Required next:` entry — gather missing info to reclassify.

## Overflow to `impact.md`

If the table has more than ~15 rows, promote it to `impact.md`:
- Leave a one-line summary in `analysis-index.md`: "Impact classification in impact.md: 8 direct, 5 indirect, 4 potential."
- `impact.md` holds the full table plus Direct/Indirect/Potential detail sections.
- The index still carries a short "Direct impact" bullet list for at-a-glance view.

See also:
- `../SKILL.md`
- `../references/impact-classes.md`
- `../references/dependency-trace.md`
- `../../../shared/references/evidence-rules.md`
