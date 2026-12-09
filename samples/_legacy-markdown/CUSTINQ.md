# CUSTINQ

> **SYNTHETIC STAND-IN.** Hand-made for local testing (T-018). This is NOT output of the corporate source-to-Markdown converter, whose real format is Unknown (D-006, D-010). The authoritative source is `../programs/CUSTINQ.cbl`.

| Field | Value |
|---|---|
| Member | CUSTINQ |
| Type | COBOL program (CICS online) |
| Library (synthetic) | SYN.CUST.COBOL(CUSTINQ) |
| Source file | ../programs/CUSTINQ.cbl |

```cobol
       IDENTIFICATION DIVISION.
       PROGRAM-ID. CUSTINQ.
      ******************************************************************
      * SYNTHETIC SAMPLE - NOT REAL OR PRODUCTION CODE.                *
      * CICS ONLINE CUSTOMER INQUIRY (TRANSACTION CINQ).               *
      * INPUT  : 'CINQ CCCCCCCC A'  (CUSTOMER ID, OPTIONAL ACTION)     *
      * ACTION 'S' SUSPENDS THE CUSTOMER ON THE MASTER FILE.           *
      * FILE   : CUSTMST (VSAM KSDS, KEY = CUST-ID)                    *
      ******************************************************************
       ENVIRONMENT DIVISION.
       DATA DIVISION.
       WORKING-STORAGE SECTION.
       01  WS-INPUT.
           05  WS-IN-TRANID            PIC X(04).
           05  FILLER                  PIC X(01).
           05  WS-IN-CUST-ID           PIC X(08).
           05  FILLER                  PIC X(01).
           05  WS-IN-ACTION            PIC X(01).
               88  WS-ACTION-SUSPEND             VALUE 'S'.
       01  WS-INPUT-LEN                PIC S9(04) COMP VALUE 15.
       01  WS-OUTPUT-LEN               PIC S9(04) COMP VALUE 78.
       01  WS-RESP                     PIC S9(08) COMP.
       01  WS-OUTPUT.
           05  FILLER                  PIC X(09) VALUE 'CUSTOMER '.
           05  WO-CUST-ID              PIC X(08).
           05  FILLER                  PIC X(01) VALUE SPACE.
           05  WO-CUST-NAME            PIC X(30).
           05  FILLER                  PIC X(08) VALUE ' STATUS '.
           05  WO-CUST-STATUS          PIC X(01).
           05  FILLER                  PIC X(01) VALUE SPACE.
           05  WO-MESSAGE              PIC X(20).
           COPY CUSTREC.
       PROCEDURE DIVISION.
       0000-MAIN.
           MOVE SPACES TO WS-INPUT
           EXEC CICS RECEIVE
                INTO(WS-INPUT)
                LENGTH(WS-INPUT-LEN)
                RESP(WS-RESP)
           END-EXEC
           MOVE SPACES TO WO-MESSAGE
           IF WS-ACTION-SUSPEND
              PERFORM 2000-SUSPEND-CUSTOMER
           ELSE
              PERFORM 1000-READ-CUSTOMER
           END-IF
           PERFORM 3000-SEND-RESPONSE
           EXEC CICS RETURN END-EXEC.
       1000-READ-CUSTOMER.
           EXEC CICS READ
                FILE('CUSTMST')
                INTO(CUST-RECORD)
                RIDFLD(WS-IN-CUST-ID)
                RESP(WS-RESP)
           END-EXEC
           IF WS-RESP NOT = DFHRESP(NORMAL)
              MOVE 'CUSTOMER NOT FOUND' TO WO-MESSAGE
           END-IF.
       2000-SUSPEND-CUSTOMER.
           EXEC CICS READ
                FILE('CUSTMST')
                INTO(CUST-RECORD)
                RIDFLD(WS-IN-CUST-ID)
                UPDATE
                RESP(WS-RESP)
           END-EXEC
           IF WS-RESP = DFHRESP(NORMAL)
              SET CUST-SUSPENDED TO TRUE
              EXEC CICS REWRITE
                   FILE('CUSTMST')
                   FROM(CUST-RECORD)
                   RESP(WS-RESP)
              END-EXEC
              MOVE 'CUSTOMER SUSPENDED' TO WO-MESSAGE
           ELSE
              MOVE 'CUSTOMER NOT FOUND' TO WO-MESSAGE
           END-IF.
       3000-SEND-RESPONSE.
           MOVE WS-IN-CUST-ID TO WO-CUST-ID
           IF WO-MESSAGE NOT = 'CUSTOMER NOT FOUND'
              MOVE CUST-NAME   TO WO-CUST-NAME
              MOVE CUST-STATUS TO WO-CUST-STATUS
           END-IF
           EXEC CICS SEND TEXT
                FROM(WS-OUTPUT)
                LENGTH(WS-OUTPUT-LEN)
                ERASE
                FREEKB
           END-EXEC.
```
