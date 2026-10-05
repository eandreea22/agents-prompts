---
description: 'IBM MQ review checklist (queues, message format, MQ calls, reason codes, syncpoint, retry and poison messages). Read when an artifact calls MQOPEN, MQPUT, MQPUT1, or MQGET, including converted Markdown.'
applyTo: '**/mq/**/*.md'
---

# MQ checklist

## Check when present

- Calls: MQCONN, MQOPEN, MQPUT, MQPUT1, MQGET, MQCLOSE, MQCMIT, and MQBACK, and the paragraph that issues each.
- Queues: the queue name or the variable that holds it, and the open options (input, output, browse).
- Message format: the copybook or layout of the message, message length and buffer size, and the MQMD fields set (format, persistence, expiry, MsgId, CorrelId).
- Correlation: how replies are matched to requests (MsgId, CorrelId), and the wait interval on MQGET.
- Reason-code handling after each call (completion code and reason code), including no message available (2033) and truncation (2080).
- Unit of work: syncpoint options on put and get, commit and backout points, and coordination with DB2 or CICS syncpoint.
- Retry, duplicate, and poison messages: backout count checks, backout or dead-letter queue use, and the risk of reprocessing.
- Request when missing: message layout copybooks, the queue definitions, and the program on the other side of each queue.

## Do not claim without evidence

- Do not assume message delivery guarantees, persistence, or ordering without evidence in the code or the queue definitions.
- Do not assume queue configuration (backout threshold, dead-letter queue, triggering) without the definitions.

## Cite as

Use the MQ reference block in [traceability](traceability.instructions.md).
