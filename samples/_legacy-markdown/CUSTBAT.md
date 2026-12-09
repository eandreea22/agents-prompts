# CUSTBAT

> **SYNTHETIC STAND-IN.** Hand-made for local testing (T-018). This is NOT output of the corporate source-to-Markdown converter, whose real format is Unknown (D-006, D-010). The authoritative source is `../programs/CUSTBAT.cbl`.

| Field | Value |
|---|---|
| Member | CUSTBAT |
| Type | COBOL program (batch) |
| Library (synthetic) | SYN.CUST.COBOL(CUSTBAT) |
| Source file | ../programs/CUSTBAT.cbl |

```cobol
       IDENTIFICATION DIVISION.
       PROGRAM-ID. CUSTBAT.
      ******************************************************************
      * SYNTHETIC SAMPLE - NOT REAL OR PRODUCTION CODE.                *
      * DAILY CUSTOMER STATUS UPDATE - BATCH DRIVER.                   *
      * READS CUSTIN, VALIDATES EACH RECORD VIA CUSTVAL, UPDATES DB2   *
      * TABLE SYNCUST.CUSTOMER VIA CUSTDB2, WRITES REPORT TO RPTOUT.   *
      * RUN UNDER IKJEFT01 BY JOB CUSTJOB STEP010.                     *
      ******************************************************************
       ENVIRONMENT DIVISION.
       INPUT-OUTPUT SECTION.
       FILE-CONTROL.
           SELECT CUST-IN-FILE  ASSIGN TO CUSTIN
                  FILE STATUS IS WS-IN-STATUS.
           SELECT RPT-OUT-FILE  ASSIGN TO RPTOUT
                  FILE STATUS IS WS-RPT-STATUS.
       DATA DIVISION.
       FILE SECTION.
       FD  CUST-IN-FILE
           RECORDING MODE IS F
           RECORD CONTAINS 80 CHARACTERS.
           COPY CUSTREC.
       FD  RPT-OUT-FILE
           RECORDING MODE IS F
           RECORD CONTAINS 133 CHARACTERS.
       01  RPT-RECORD                  PIC X(133).
       WORKING-STORAGE SECTION.
       01  WS-FILE-STATUSES.
           05  WS-IN-STATUS            PIC X(02).
           05  WS-RPT-STATUS           PIC X(02).
       01  WS-SWITCHES.
           05  WS-EOF-SW               PIC X(01) VALUE 'N'.
               88  WS-EOF                        VALUE 'Y'.
       01  WS-COUNTERS.
           05  WS-READ-CNT             PIC 9(07) COMP-3 VALUE 0.
           05  WS-UPD-CNT              PIC 9(07) COMP-3 VALUE 0.
           05  WS-REJ-CNT              PIC 9(07) COMP-3 VALUE 0.
       01  WS-VAL-RC                   PIC S9(04) COMP VALUE 0.
      *    PARAMETER AREA PASSED TO CUSTDB2 (MUST MATCH LK-DB2-PARMS)
       01  WS-DB2-PARMS.
           05  WS-DB2-FUNCTION         PIC X(01).
           05  WS-DB2-CUST-ID          PIC X(08).
           05  WS-DB2-NEW-STATUS       PIC X(01).
           05  WS-DB2-OLD-STATUS       PIC X(01).
           05  WS-DB2-RETURN-CODE      PIC S9(04) COMP.
           05  WS-DB2-SQLCODE          PIC S9(09) COMP.
       01  WS-RPT-DETAIL.
           05  FILLER                  PIC X(01) VALUE SPACE.
           05  RD-CUST-ID              PIC X(08).
           05  FILLER                  PIC X(02) VALUE SPACES.
           05  RD-OLD-STATUS           PIC X(01).
           05  FILLER                  PIC X(04) VALUE ' -> '.
           05  RD-NEW-STATUS           PIC X(01).
           05  FILLER                  PIC X(02) VALUE SPACES.
           05  RD-RESULT               PIC X(10).
           05  FILLER                  PIC X(104) VALUE SPACES.
       PROCEDURE DIVISION.
       0000-MAINLINE.
           PERFORM 1000-INITIALIZE
           PERFORM 2000-PROCESS-RECORD UNTIL WS-EOF
           PERFORM 9000-TERMINATE
           GOBACK.
       1000-INITIALIZE.
           OPEN INPUT  CUST-IN-FILE
                OUTPUT RPT-OUT-FILE
           IF WS-IN-STATUS NOT = '00'
              DISPLAY 'CUSTBAT: OPEN CUSTIN FAILED ' WS-IN-STATUS
              MOVE 16 TO RETURN-CODE
              GOBACK
           END-IF
           PERFORM 2100-READ-CUSTIN.
       2000-PROCESS-RECORD.
           ADD 1 TO WS-READ-CNT
           CALL 'CUSTVAL' USING CUST-RECORD WS-VAL-RC
           IF WS-VAL-RC NOT = ZERO
              ADD 1 TO WS-REJ-CNT
              MOVE 'REJECTED'  TO RD-RESULT
              MOVE SPACE       TO RD-OLD-STATUS
           ELSE
              PERFORM 3000-UPDATE-DB2
           END-IF
           MOVE CUST-ID        TO RD-CUST-ID
           MOVE CUST-STATUS    TO RD-NEW-STATUS
           WRITE RPT-RECORD FROM WS-RPT-DETAIL
           PERFORM 2100-READ-CUSTIN.
       2100-READ-CUSTIN.
           READ CUST-IN-FILE
              AT END SET WS-EOF TO TRUE
           END-READ.
       3000-UPDATE-DB2.
           MOVE 'U'            TO WS-DB2-FUNCTION
           MOVE CUST-ID        TO WS-DB2-CUST-ID
           MOVE CUST-STATUS    TO WS-DB2-NEW-STATUS
           CALL 'CUSTDB2' USING WS-DB2-PARMS
           MOVE WS-DB2-OLD-STATUS TO RD-OLD-STATUS
           IF WS-DB2-RETURN-CODE = ZERO
              ADD 1 TO WS-UPD-CNT
              MOVE 'UPDATED'   TO RD-RESULT
           ELSE
              ADD 1 TO WS-REJ-CNT
              MOVE 'DB2 ERROR' TO RD-RESULT
              DISPLAY 'CUSTBAT: CUSTDB2 SQLCODE ' WS-DB2-SQLCODE
           END-IF.
       9000-TERMINATE.
           DISPLAY 'CUSTBAT: RECORDS READ     ' WS-READ-CNT
           DISPLAY 'CUSTBAT: RECORDS UPDATED  ' WS-UPD-CNT
           DISPLAY 'CUSTBAT: RECORDS REJECTED ' WS-REJ-CNT
           CLOSE CUST-IN-FILE
                 RPT-OUT-FILE
           IF WS-REJ-CNT > ZERO
              MOVE 4 TO RETURN-CODE
           END-IF.
```
