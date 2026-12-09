# Test anomaly reports (input for /log-anomaly)

> **SYNTHETIC.** Made-up tester reports for local testing of `/log-anomaly` (T-030, D-010). No real environment, data, or job output. Paste one report at a time after the command, for example `/log-anomaly <text of report 1>`.

## Report 1

- Reported by: tester T1 (synthetic)
- Date: 2026-10-06
- Environment: system test (synthetic), after the CR-SYN-001 build
- Test case: TC-STAT-07, closed customer must not be reactivated (BR-02)
- Input: one CUSTIN record for customer `C0000***` (masked), current status `C ` in DB2, new status `A `
- Expected: the transaction is rejected and shown as rejected on the daily report (BR-02)
- Actual: the daily report shows the line with result `UPDATED`; a DB2 query afterwards shows CUST_STATUS = `A `
- Evidence provided: the report line above, copied by hand. No job log attached. STEP010 ended with RC 0000 (as seen by the tester).

## Report 2

- Reported by: tester T2 (synthetic)
- Date: 2026-10-06
- Environment: system test (synthetic), after the CR-SYN-001 build
- Test case: TC-RPT-02, report shows two-character statuses (BR-04)
- Input: a CUSTIN record that changes customer `C0000***` (masked) from `S ` to `SD`
- Expected: old status `S ` and new status `SD` in the report columns
- Actual: the new status column shows only `S`; the following columns look shifted by one position in some lines (tester's impression, not measured)
- Evidence provided: none besides the description above.
