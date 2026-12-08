# jcl-analysis reference: condition handling

Read by `.github/skills/jcl-analysis/SKILL.md` when a job uses `COND=` or `IF/THEN/ELSE/ENDIF`.

## COND= on a step

```jcl
//STEP2 EXEC PGM=XYZ,COND=(4,LT,STEP1)
```

Rule: `COND=(n,op,step)` **bypasses** the step when `n op RC` is true, where RC is the return code of the named step.

- Example above: bypass STEP2 when `4 < RC(STEP1)`, that is when STEP1 RC is greater than 4. STEP2 runs when STEP1 RC is 0 to 4.
- Without a step name (`COND=(4,LT)`), the test is applied to every previous step's RC.
- Operators: `EQ`, `NE`, `LT`, `LE`, `GT`, `GE`. The left operand is the constant `n`; the right operand is the RC.

### Multiple tests

```jcl
//STEP3 EXEC PGM=ABC,COND=((4,LT),(8,EQ,STEP1))
```

Up to eight tests, OR'd: the step is bypassed if any test is true.

### COND on the JOB card

Applies to every step. If any test is true, all remaining steps are bypassed and step-level COND is ignored.

### Abends, EVEN, ONLY

- After an abend, later steps are bypassed by default. RC tests in `COND=` do not apply to an abended step (it has no RC).
- `COND=EVEN`: run this step even if a previous step abended.
- `COND=ONLY`: run this step only if a previous step abended.
- EVEN or ONLY can be combined with RC tests: `COND=((8,LE),EVEN)`.

## IF/THEN/ELSE/ENDIF

```jcl
//CHK1   IF (STEP1.RC = 0) THEN
//STEP2  EXEC PGM=XYZ
//       ELSE
//STEP3  EXEC PGM=XYZERR
//       ENDIF
```

- Steps between THEN and ELSE (or ENDIF) run when the expression is true; steps after ELSE run when it is false.
- Expression subjects: `stepname.RC`, `RC` (highest RC so far), `stepname.ABEND`, `ABEND`, `ABENDCC=Sxxx`, `stepname.RUN` (the step ran).
- Operators: `=`, `<`, `>`, `<=`, `>=`, `^=` (or `EQ`, `LT`, ...), joined with `&` (AND) and `|` (OR), negated with `NOT`.
- After an abend, steps inside an IF run only if the expression tests `ABEND`, `ABENDCC`, or `NOT stepname.RUN`. A plain RC test is false for an abended step.

```jcl
//CHK2   IF (ABEND | STEP1.RC > 4) THEN
//ERRSTEP EXEC PGM=XYZERR
//       ENDIF
```

## PROC steps

- `COND=` on `EXEC procname` applies to every step in the PROC unless overridden as `COND.procstep=`.
- `stepname.RC` for a PROC invocation must name the PROC step: `jobstep.procstep.RC`.

## Common defects

- **Reversed reading of COND**: `COND=(0,NE,STEP1)` means bypass when STEP1 RC is not 0, so the step runs only after RC 0. Report the run condition in plain words.
- **Downstream step does not test the producer's RC**: it may run on incomplete output when the producer ends with a warning or error RC.
- **Error or cleanup step without EVEN, ONLY, or an ABEND test**: it is bypassed after an abend and never runs.
- **Long multi-test COND**: hard to read; note that IF/THEN/ELSE expresses the same logic more clearly.

## Flow analysis

For each step, record:

- When it runs, in plain words (for example `runs if STEP1 RC <= 4; bypassed after any abend`).
- Which later steps depend on its RC or its output datasets.
- Whether an abend in this step is handled by a later step.

## Cite as

Use the JCL reference block in `.github/skills/jcl-analysis/references/jcl-rules.md`.
