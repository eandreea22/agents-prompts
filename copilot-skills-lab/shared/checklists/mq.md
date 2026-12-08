# MQ checklist

Shared checklist for IBM MQ calls in COBOL. Read when the source contains `MQCONN`, `MQOPEN`, `MQPUT`, `MQPUT1`, or `MQGET`.

## Check when present

- **Verbs:**
  - `MQCONN`: connect to the queue manager.
  - `MQOPEN`: open a queue (object name in the object descriptor).
  - `MQPUT` / `MQPUT1`: put a message.
  - `MQGET`: get a message.
  - `MQCLOSE`: close a queue.
  - `MQDISC`: disconnect.
- **Completion and reason codes:** every call returns `COMPCODE` and `REASON`; both must be checked.
- **Correlation:** `MQMD-CORRELID` matches a reply to its request.
- **Persistence:** `MQMD-PERSISTENCE` decides whether a message survives a queue-manager restart.
- **Unit of work:** `MQPUT` / `MQGET` run in or out of syncpoint per the put/get options. Mismatched boundaries cause duplicate or lost messages.
- **Poison messages:** a message that repeatedly fails processing should be routed to a dead-letter or backout queue after N retries.
- **Queue names:** record the literal; a name held in a variable is resolved only when its value is visible, otherwise `Unknown - To be confirmed`.

## Do not claim without evidence

- Never invent reason-code values beyond what the source checks.
- Queue definitions, queue-manager names, and triggering are Unknown unless provided.
- `CSQ*` copybooks are system-supplied: never request them.

## Finding example

```text
Finding: ZZPROG1 does not test REASON after MQGET in 4100-GET-REQ; a 2033 (no message available) is not distinguished from success.
Evidence:
  MQ: queue held in QH-OBJ (name Unknown - To be confirmed)
  Operation: MQGET
  Location: ZZPROG1 / 4100-GET-REQ
  Evidence: "CALL 'MQGET' USING MQH-CONN, QH-OBJ, MQMD, MQGMO, WS-LEN, WS-BUF, WS-ACTLEN, WS-COMPCODE, WS-REASON." (src:267)
Impact: direct - no-message and timeout cases are both treated as success.
Confidence: Confirmed (80) - code read; WS-REASON is not tested after the call.
Recommendation: branch on WS-REASON and handle 2033 explicitly. Not validated in the current environment.
```

## Cite as

Use the MQ reference block in `shared/templates/finding-format.md`.
