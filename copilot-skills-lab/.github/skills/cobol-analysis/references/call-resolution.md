# cobol-analysis - reference: CALL resolution

How to resolve and cite `CALL` statements in one COBOL program. Read when the program contains any `CALL`. Edge statuses (Resolved, Unresolved, System, Dynamic-unknown) are defined in the "Forward edges" section of `shared/references/dependency-search.md`.

## Static CALL

```cobol
CALL 'ZZRATE02' USING WS-RATE-REQUEST, WS-RATE-RESPONSE.
```

- **Target** is a literal (`'ZZRATE02'`). The module is bound by name.
- **Evidence** - cite the exact statement and paragraph.
- **If the target is in the workspace** - check for an existing `programs/<MEMBER>.md` and offer reuse (SKILL.md step 6). Do not analyze it in full here; suggest `cobol-analysis` on it as the next step if its behavior matters.
- **If the target is not in the workspace** - add a `Required next:` item: Blocking if its behavior affects the current conclusion, Non-blocking otherwise.

## Dynamic CALL

```cobol
MOVE 'ZZRATE02' TO WS-TARGET.
CALL WS-TARGET USING WS-RATE-REQUEST, WS-RATE-RESPONSE.
```

- **Target** is a variable. Possible values depend on all assignments reaching the call site.
- List every value the variable could hold, based on `MOVE`, `SET`, or `VALUE` clauses the agent can trace. Each traced value is an `Inference` target with a 0-100 score reflecting how many paths were traced.
- If the values are not derivable (for example read from a file or table), cite the variable and record the target as `Unknown - To be confirmed`.

## Parameter passing

- **`BY REFERENCE`** (default) - the caller's data item is passed; the callee can modify it.
- **`BY CONTENT`** - a copy is passed at call time; callee changes do not propagate.
- **`BY VALUE`** - the value is passed; callee changes do not propagate.
- The callee's `LINKAGE SECTION` and `PROCEDURE DIVISION USING` describe the expected parameters.

Record the parameter mode when it is non-default, because it changes the caller/callee contract.

## Flow after CALL

- **`ON EXCEPTION` / `ON OVERFLOW`** - handles a target that cannot be loaded. Note the handler path.
- **No `ON EXCEPTION`** on a dynamic CALL - a load failure causes a runtime abend. Record a finding (unhandled call-load failure) in the format of `shared/templates/finding-format.md`, with the recommendation followed by `Not validated in the current environment.`
