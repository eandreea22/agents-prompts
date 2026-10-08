# jcl-analysis — skill reference: condition handling

Rules for analyzing `COND=` and `IF/THEN/ELSE/ENDIF` in JCL.

## COND= syntax

### Step-level COND

```jcl
//STEP2 EXEC PGM=XYZ,COND=(4,LT,STEP1)
```

Reads: "skip STEP2 if 4 is less than STEP1's RC". That is, STEP2 skips when STEP1 RC > 4.

### Multiple conditions

```jcl
//STEP3 EXEC PGM=ABC,COND=((4,LT),(8,EQ,STEP1))
```

Reads: "skip STEP3 if any previous step's RC > 4, OR if STEP1's RC == 8". The conditions are OR'd. If any is true → skip.

### Operators

`EQ`, `NE`, `LT`, `LE`, `GT`, `GE`. The left operand is the literal; the right operand is the step's RC.

### COND=EVEN and COND=ONLY

- `COND=EVEN` — execute this step even if a prior step abended.
- `COND=ONLY` — execute this step only if a prior step abended.

**Important: standard COND= tests RC. An abend (`S0C7`, `S806`, etc.) is NOT an RC. Standard COND= does not catch abends.** Use `COND=EVEN` to execute after an abend, `COND=ONLY` to execute instead of continuing.

## IF/THEN/ELSE/ENDIF

Modern, preferred form:

```jcl
//IFLBL  IF (STEP1.RC = 0) THEN
//STEP2  EXEC PGM=XYZ
//      ELSE
//STEP3  EXEC PGM=XYZERR
//      ENDIF
```

- Tests RC of a named step.
- Supports `STEP1.RUN` to test whether the step ran (not skipped).
- Supports `ABEND`, `ABENDCC`, `RC` as condition subjects.

### Abend-aware condition

```jcl
//IFLBL  IF (STEP1.RC = 0 & STEP2.RC = 0) THEN
//      ELSE IF (ABEND) THEN
//ERRSTEP EXEC PGM=XYZERR
//      ENDIF
```

Catches abends explicitly.

## Common defects

- **Testing RC when an abend is possible** — abends slip through RC-based conditions.
- **Multiple-step COND=** without clearly documenting the OR semantics.
- **Nested COND without `IF/THEN/ELSE/ENDIF`** — hard to read; migrate to IF.
- **STEP2 depends on STEP1's output; STEP2's COND does not check STEP1.RC** — STEP2 runs on a bad STEP1 output.

## Flow analysis

For each step, record:
- The condition under which it runs.
- The downstream steps that depend on its RC or output.
- Whether an abend in this step is handled.

## Cite as

JCL reference block from `jcl-rules.md`.

See also:
- `jcl-rules.md`
- `dataset-tracking.md`
- `../../../shared/references/evidence-rules.md`
