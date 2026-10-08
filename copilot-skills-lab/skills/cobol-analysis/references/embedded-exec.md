# cobol-analysis — skill reference: embedded EXEC statements

Rules for analyzing `EXEC SQL`, `EXEC CICS`, and MQ verbs inside a COBOL program. Load the relevant section when the corresponding marker appears.

## SQL section (`EXEC SQL`)

- **Terminator** — every statement ends with `END-EXEC`. If missing, the compiler would have rejected it; if the agent sees unterminated SQL in source, flag the source as suspect.
- **SQLCODE check** — must appear after every `EXEC SQL` call. Values the application typically handles:
  - `0` — success.
  - `+100` — no row found. Common for `SELECT ... INTO` with no match; also for `FETCH` past end.
  - `-803` — duplicate key.
  - `-805` — plan/package out of date.
  - `-818` — plan/program timestamp mismatch.
  - `-911` / `-913` — deadlock or timeout. The DB2 engine rolls back.
  - Other negatives — treat as error.
- **Cursor pattern** — `DECLARE … CURSOR WITH HOLD?`, `OPEN`, `FETCH` in a loop until `+100`, `CLOSE`. Each verb needs its own SQLCODE check.
- **Unit of work** — `COMMIT` / `ROLLBACK` boundaries. In CICS, syncpoints commit SQL implicitly.
- **DCLGEN** — if the program `COPY`s a DCLGEN copybook (names typically match the table), link the table.

### SQL finding example

```text
Finding: ZZPROG1 does not check SQLCODE after the INSERT in 2200-SAVE-CUST; a -803 (duplicate key) is silently ignored.
Evidence:
  Source: ZZPROG1.cbl
  Paragraph: 2200-SAVE-CUST
  Line: src:187
  Evidence: "EXEC SQL INSERT INTO CUSTOMER (...) VALUES (...) END-EXEC."
Impact: direct — silent duplicate-key failures.
Confidence: Confirmed (90) — code read; no SQLCODE test after the INSERT.
Recommendation: add SQLCODE check branching to 9000-ERROR on non-zero. Not validated in the current environment.
```

## CICS section (`EXEC CICS`)

- **Response handling** — `RESP(ws-resp)` or `RESP2(ws-resp2)` captures the return. Must be checked.
- **Common commands:**
  - `LINK` — synchronous call, returns.
  - `XCTL` — synchronous call, does not return.
  - `START` — asynchronous.
  - `READ` / `WRITE` / `REWRITE` / `DELETE` — file ops via CICS.
  - `SEND MAP` / `RECEIVE MAP` — BMS screens.
  - `RETURN TRANSID` — pseudo-conversational handoff.
- **COMMAREA** — the byte buffer passed to `LINK` / `XCTL` / `RETURN`. The receiver's `DFHCOMMAREA` layout must match the sender's.
- **Channels and containers** — modern CICS replacement for COMMAREA; `EXEC CICS PUT CONTAINER` / `GET CONTAINER` with explicit channel.
- **Pseudo-conversational re-entry** — `WORKING-STORAGE` does not persist across `RETURN TRANSID`. State belongs in CICS temporary storage or in COMMAREA.
- **Syncpoint** — `EXEC CICS SYNCPOINT` for commit; `SYNCPOINT ROLLBACK` for rollback.

### CICS finding example

```text
Finding: ZZPROG1 performs EXEC CICS READ without RESP handling in 3100-READ-CUST.
Evidence:
  Source: ZZPROG1.cbl
  Paragraph: 3100-READ-CUST
  Line: src:220
  Evidence: "EXEC CICS READ FILE('CUSTF') INTO(WS-REC) RIDFLD(WS-KEY) END-EXEC."
Impact: direct — resource failure masked.
Confidence: Confirmed (85).
Recommendation: add RESP/RESP2 handling. Not validated in the current environment.
```

## MQ section

- **Common verbs:**
  - `MQCONN` — connect to the queue manager.
  - `MQOPEN` — open a queue.
  - `MQPUT` / `MQPUT1` — put a message.
  - `MQGET` — get a message.
  - `MQCLOSE` — close a queue.
  - `MQDISC` — disconnect.
- **Reason code** — every call returns `COMPCODE` and `REASON`. Must be checked.
- **Correlation** — `MQMD-CORRELID` matches a reply to a request.
- **Persistent vs. non-persistent** — `MQMD-PERSISTENCE` determines whether a message survives a QM restart.
- **Unit of work** — `MQPUT` / `MQGET` can be in-syncpoint or out-of-syncpoint via `MQMD-OPTIONS`. Mismatched boundaries cause message duplication or loss.
- **Poison messages** — a message that repeatedly fails `MQGET` processing. The application should route it to a dead-letter queue after N retries.

### MQ finding example

```text
Finding: ZZPROG1 does not test REASON after MQGET in 4100-GET-REQ; a 2033 (no msg available) is confused with a timeout.
Evidence:
  Source: ZZPROG1.cbl
  Paragraph: 4100-GET-REQ
  Line: src:267
  Evidence: "CALL 'MQGET' USING MQH-CONN, QH-OBJ, MQMD, MQGMO, WS-LEN, WS-BUF, WS-ACTLEN, WS-COMPCODE, WS-REASON."
Impact: direct — timeout and no-message both treated as success.
Confidence: Confirmed (80).
Recommendation: branch on WS-REASON; handle 2033 explicitly. Not validated in the current environment.
```

## Cite as

Use the appropriate reference block per domain. See `../../../shared/templates/finding-format.md` for the structures.

## Hard constraints

- Never invent SQLCODE, RESP, or MQ reason-code values beyond what the source checks.
- Never claim handling of a condition that is not in the code.
- IBM-supplied members (`SQLCA`, `DFHCOMMAREA`, `CSQ*`) — document from standard references; do not request as missing.

See also:
- `cobol-rules.md`
- `call-resolution.md`
- `../../../shared/references/no-fabrication.md`
