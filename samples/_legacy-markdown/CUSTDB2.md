# CUSTDB2

> **SYNTHETIC STAND-IN.** Hand-made for local testing (T-018). This is NOT output of the corporate source-to-Markdown converter, whose real format is Unknown (D-006, D-010). The authoritative source is `../programs/CUSTDB2.cbl`.

| Field | Value |
|---|---|
| Member | CUSTDB2 |
| Type | COBOL program (batch subprogram, DB2) |
| Library (synthetic) | SYN.CUST.COBOL(CUSTDB2) |
| Source file | ../programs/CUSTDB2.cbl |

```cobol
       IDENTIFICATION DIVISION.
       PROGRAM-ID. CUSTDB2.
      ******************************************************************
      * SYNTHETIC SAMPLE - NOT REAL OR PRODUCTION CODE.                *
      * DB2 ACCESS SUBPROGRAM FOR TABLE SYNCUST.CUSTOMER.              *
      * FUNCTION 'U' : READ CURRENT STATUS, THEN UPDATE TO NEW STATUS. *
      * CALLED BY CUSTBAT.                                             *
      ******************************************************************
       ENVIRONMENT DIVISION.
       DATA DIVISION.
       WORKING-STORAGE SECTION.
           EXEC SQL INCLUDE SQLCA END-EXEC.
           EXEC SQL INCLUDE DCLCUST END-EXEC.
       01  WS-ERR-MSG.
           05  WS-ERR-LEN              PIC S9(04) COMP VALUE 720.
           05  WS-ERR-TEXT             PIC X(72) OCCURS 10 TIMES.
       01  WS-ERR-LRECL                PIC S9(09) COMP VALUE 72.
       LINKAGE SECTION.
       01  LK-DB2-PARMS.
           05  LK-FUNCTION             PIC X(01).
           05  LK-CUST-ID              PIC X(08).
           05  LK-NEW-STATUS           PIC X(01).
           05  LK-OLD-STATUS           PIC X(01).
           05  LK-RETURN-CODE          PIC S9(04) COMP.
           05  LK-SQLCODE              PIC S9(09) COMP.
       PROCEDURE DIVISION USING LK-DB2-PARMS.
       0000-MAIN.
           MOVE ZERO TO LK-RETURN-CODE
                        LK-SQLCODE
           EVALUATE LK-FUNCTION
              WHEN 'U'
                 PERFORM 1000-SELECT-CUSTOMER
                 IF LK-RETURN-CODE = ZERO
                    PERFORM 2000-UPDATE-STATUS
                 END-IF
              WHEN OTHER
                 MOVE 12 TO LK-RETURN-CODE
           END-EVALUATE
           GOBACK.
       1000-SELECT-CUSTOMER.
           MOVE LK-CUST-ID TO CUST-ID OF DCLCUSTOMER
           EXEC SQL
              SELECT CUST_STATUS
                INTO :DCLCUSTOMER.CUST-STATUS
                FROM SYNCUST.CUSTOMER
               WHERE CUST_ID = :DCLCUSTOMER.CUST-ID
           END-EXEC
           EVALUATE SQLCODE
              WHEN 0
                 MOVE CUST-STATUS OF DCLCUSTOMER TO LK-OLD-STATUS
              WHEN 100
                 MOVE 8 TO LK-RETURN-CODE
              WHEN OTHER
                 PERFORM 9000-SQL-ERROR
           END-EVALUATE.
       2000-UPDATE-STATUS.
           MOVE LK-NEW-STATUS TO CUST-STATUS OF DCLCUSTOMER
           EXEC SQL
              UPDATE SYNCUST.CUSTOMER
                 SET CUST_STATUS = :DCLCUSTOMER.CUST-STATUS,
                     LAST_UPD_TS = CURRENT TIMESTAMP
               WHERE CUST_ID     = :DCLCUSTOMER.CUST-ID
           END-EXEC
           IF SQLCODE NOT = 0
              PERFORM 9000-SQL-ERROR
           END-IF.
       9000-SQL-ERROR.
           MOVE SQLCODE TO LK-SQLCODE
           MOVE 16      TO LK-RETURN-CODE
           CALL 'DSNTIAR' USING SQLCA WS-ERR-MSG WS-ERR-LRECL
           DISPLAY 'CUSTDB2: ' WS-ERR-TEXT(1).
```
