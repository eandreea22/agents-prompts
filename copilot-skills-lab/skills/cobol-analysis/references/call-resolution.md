# cobol-analysis — skill reference: CALL resolution

How to resolve and cite `CALL` statements in COBOL. Load this reference when the program contains any `CALL`.

## Static CALL

```cobol
CALL 'ZZRATE02' USING WS-RATE-REQUEST, WS-RATE-RESPONSE.
```

- **Target** is a literal (`'ZZRATE02'`). The link editor binds the specific module at build time.
- **Classification** — direct dependency on the named program.
- **Evidence** — cite the exact line.
- **If `ZZRATE02` is in the workspace** — the agent can analyze it as a dependency (one level only per the cobol-analysis workflow); offer reuse per the dep-reuse rule.
- **If `ZZRATE02` is not in the workspace** — add `Required next:` Blocking entry for its retrieval if its behavior affects the current conclusion; Non-blocking otherwise.

## Dynamic CALL

```cobol
MOVE 'ZZRATE02' TO WS-TARGET.
CALL WS-TARGET USING WS-RATE-REQUEST, WS-RATE-RESPONSE.
```

- **Target** is a variable. Possible values depend on all assignments reaching the call site.
- **Classification** — list every value the variable could hold (based on `MOVE` / `COMPUTE` / `SET` statements the agent can trace). Each possible target is a potential dependency.
- **If the possible values are not derivable** — cite the variable and record the resolved target as `Unknown - To be confirmed`.
- **Dynamic CALL is harder to maintain** — flag as `Inference` for the dependency relationship, with a confidence score reflecting how many of the possible paths the agent could trace.

## Parameter passing

- **`BY REFERENCE`** (default) — the caller's data item is passed; the callee can modify it.
- **`BY VALUE`** — a copy is passed; callee changes do not propagate.
- **`BY CONTENT`** — the data is copied at call time; callee changes do not propagate.
- **`USING linkage-item`** on the callee side — the callee's `LINKAGE SECTION` describes what the parameters look like.

Record parameter type when non-default (`BY VALUE` or `BY CONTENT`) because it changes caller/callee contract.

## Flow after CALL

- **`ON EXCEPTION` / `ON OVERFLOW`** — handles the case where the dynamic target cannot be loaded. Note the handler path.
- **No `ON EXCEPTION`** on a dynamic CALL — a load failure causes a runtime abend. Flag as a finding with `Impact: direct — unhandled call-load failure`.

## Cite as

Finding block for a CALL-related issue:

```text
Finding: ZZPROG1 performs a dynamic CALL on WS-TARGET without ON EXCEPTION handler; a load failure aborts the program.
Evidence:
  Source: ZZPROG1.cbl
  Paragraph: 3000-DISPATCH
  Line: src:231
  Evidence: "CALL WS-TARGET USING WS-REQ, WS-RSP."
Impact: direct — runtime abend on missing target.
Confidence: Confirmed (85) — code read; no ON EXCEPTION clause.
Recommendation: add `ON EXCEPTION PERFORM 9000-ERROR END-CALL`. Not validated in the current environment.
```

See also:
- `cobol-rules.md`
- `../../../shared/references/evidence-rules.md`
- `../../../shared/references/no-fabrication.md`
