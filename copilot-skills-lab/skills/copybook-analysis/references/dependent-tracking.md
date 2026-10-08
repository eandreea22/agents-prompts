# copybook-analysis — skill reference: dependent tracking

How to find and cite programs that include a copybook.

## Search

- Text-search the workspace for `COPY <name>` (case-insensitive) and `COPY  <name>` with multiple spaces.
- Also look for `++INCLUDE <name>` (CA Librarian) and `-INC <name>` (Panvalet) if the shop uses alternate inclusion syntax. Prefer the native COBOL `COPY`.
- Programs may include the copybook in `WORKING-STORAGE SECTION`, `LINKAGE SECTION`, or `FILE SECTION`. Record where.
- A single program may `COPY` the same copybook multiple times, often with `REPLACING` to adapt field names.

## Replacing clause

```cobol
COPY ZZCUST01 REPLACING ==:X:== BY ==CUST==.
```

- Note the substitution. The included layout appears with `CUST` wherever `:X:` was in the copybook.
- A program using `REPLACING` is still a dependent, but a copybook change requires reviewing the substitutions.

## Classify dependent impact

For each dependent program:

- **direct** if the copybook change touches a field the program uses.
- **indirect** if the copybook change does not touch a field the program uses but still changes the record size.
- **potential** if the agent cannot determine from the available workspace whether the program uses a changed field.

Note: determining whether a program *uses* a field often requires reading the program's full source. If source is not available, downgrade to Inference with a confidence score.

## Reporting

In the copybook's output file (`programs/<CBK>.md` with the copybook template), under `## Calling programs (if inferable)` or an equivalent dependents section:

| Dependent program | Where included | Fields used | Classification | Label |
|---|---|---|---|---|
| ZZBILL01 | WORKING-STORAGE | WS-CUST-ID, WS-CUST-STATUS | direct | Confirmed |
| ZZREPT02 | LINKAGE | WS-CUST-ID | indirect | Inference (70) |

## Workspace completeness

Always state: "Dependents outside the workspace are not analyzed." This acknowledges that the workspace may not hold every program using the copybook.

## When dependents are not available

If a change to this copybook is proposed and dependents are missing from the workspace, add a Non-blocking `Required next:` entry: "Retrieve all programs that `COPY <name>` for impact assessment." If the task is a cross-program impact analysis (not just copybook documentation), make this Blocking.

See also:
- `layout-rules.md`
- `../SKILL.md`
- `../../impact-analysis/references/dependency-trace.md`
