# CICS checklist

Shared checklist for CICS programs. Read when the source contains `EXEC CICS`, `DFHCOMMAREA`, `EIBCALEN`, or BMS map references.

## Check when present

- **Response handling:** `RESP(ws-resp)` / `RESP2(ws-resp2)` captures the result of each command and must be checked.
- **Common commands:**
  - `LINK`: synchronous call; returns.
  - `XCTL`: transfer of control; does not return.
  - `START`: asynchronous start of a transaction.
  - `READ` / `WRITE` / `REWRITE` / `DELETE` / `STARTBR`: file operations through CICS.
  - `SEND MAP` / `RECEIVE MAP`: BMS screens.
  - `RETURN TRANSID`: pseudo-conversational handoff.
- **COMMAREA:** the buffer passed on `LINK` / `XCTL` / `RETURN`. The receiver's `DFHCOMMAREA` layout must match the sender's; check `EIBCALEN` before use.
- **Channels and containers:** `EXEC CICS PUT CONTAINER` / `GET CONTAINER` with an explicit channel, the modern alternative to COMMAREA.
- **Pseudo-conversational re-entry:** `WORKING-STORAGE` does not persist across `RETURN TRANSID`; state belongs in COMMAREA or temporary storage.
- **Syncpoint:** `EXEC CICS SYNCPOINT` commits; `SYNCPOINT ROLLBACK` backs out.
- **Variable targets:** a `PROGRAM(..)` or `FILE(..)` held in a variable is resolved only when its value is visible; otherwise `Unknown - To be confirmed`.

## Do not claim without evidence

- Never invent RESP values beyond what the source checks.
- CICS file, transaction, and program definitions are Unknown unless provided.
- `DFHCOMMAREA`, `DFHAID`, `DFHBMSCA`, and `DFHEIBLK` are system-supplied: never request them.

## Finding example

```text
Finding: ZZPROG1 performs EXEC CICS READ without RESP handling in 3100-READ-CUST.
Evidence:
  CICS: program ZZPROG1
  Command: READ
  Location: ZZPROG1 / 3100-READ-CUST
  Evidence: "EXEC CICS READ FILE('CUSTF') INTO(WS-REC) RIDFLD(WS-KEY) END-EXEC." (src:220)
Impact: direct - resource failure masked.
Confidence: Confirmed (85) - code read; no RESP option on the command.
Recommendation: add RESP/RESP2 handling. Not validated in the current environment.
```

## Cite as

Use the CICS reference block in `shared/templates/finding-format.md`.
