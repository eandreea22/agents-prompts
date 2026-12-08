# Template: impact classification

Section or stand-alone file. Rendered by `documentation-generation` from `impact-analysis` evidence. Lives in the `## Impact classification` section of `analysis-index.md`, or in `impact.md` under the output root on overflow.

```markdown
## Impact classification

| # | Artifact | Type | Class | Reason | Label |
|---|---|---|---|---|---|
| 1 | ZZBILL01 | COBOL program | direct | STATUS field is MOVEd at src:118; widening breaks the move | Confirmed |
| 2 | ZZCUST01 | Copybook | direct | STATUS field widened from X to XX | Confirmed |
| 3 | ZZREPT02 | COBOL program | indirect | Includes ZZCUST01; reads ID and NAME only; recompile needed | Inference (75) |
| 4 | ZZBILJOB | JCL job | indirect | Runs ZZBILL01; invocation unchanged | Confirmed |
| 5 | ZZREPJOB | JCL job | potential | May run ZZREPT02; JCL not in workspace | Unknown |

### Direct impact - detail (optional)

<Only when a direct-impact entry needs more than a one-line Reason.
 Use the finding format.>

### Indirect impact - detail (optional)

### Potential impact - gaps (always, when potential rows exist)

<Each `potential` row corresponds to a Required next: entry; name its number.>
```

Example rows are synthetic and illustrate shape only.

## Rules

- One row per artifact.
- Class is exactly `direct`, `indirect`, or `potential`.
- Label is `Confirmed`, `Inference` (with score), or `Unknown`.
- `Reason` must say *where* in the artifact the impact lives (paragraph, section, column, step).
- `potential` entries always correspond to a `Required next:` entry.

## Overflow to `impact.md`

If the table has more than ~15 rows, promote it to `impact.md`:
- Leave a one-line summary in `analysis-index.md`: "Impact classification in `impact.md`: 8 direct, 5 indirect, 4 potential."
- `impact.md` holds the full table plus the detail sections.
- The index still carries a short direct-impact bullet list.
- Write paths as backticked text; no Markdown links.

See also:
- `.github/skills/impact-analysis/references/impact-classes.md`
- `.github/skills/impact-analysis/references/dependency-trace.md`
- `shared/references/evidence-rules.md`
