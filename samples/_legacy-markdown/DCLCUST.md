# DCLCUST

> **SYNTHETIC STAND-IN.** Hand-made for local testing (T-018). This is NOT output of the corporate source-to-Markdown converter, whose real format is Unknown (D-006, D-010). The authoritative source is `../programs/DCLCUST.cpy`.

| Field | Value |
|---|---|
| Member | DCLCUST |
| Type | COPYBOOK (DB2 DCLGEN) |
| Library (synthetic) | SYN.CUST.DCLGEN(DCLCUST) |
| Source file | ../programs/DCLCUST.cpy |

```cobol
      ******************************************************************
      * DCLGEN TABLE(SYNCUST.CUSTOMER)                                 *
      *        LIBRARY(SYN.CUST.DCLGEN(DCLCUST))                       *
      *        LANGUAGE(COBOL)                                         *
      *        QUOTE                                                   *
      * ... IS THE DCLGEN COMMAND THAT MADE THE FOLLOWING STATEMENTS   *
      * SYNTHETIC SAMPLE - NOT REAL OR PRODUCTION CODE.                *
      ******************************************************************
           EXEC SQL DECLARE SYNCUST.CUSTOMER TABLE
           ( CUST_ID                        CHAR(8) NOT NULL,
             CUST_NAME                      CHAR(30) NOT NULL,
             CUST_STATUS                    CHAR(1) NOT NULL,
             CREDIT_LIMIT                   DECIMAL(9, 2) NOT NULL,
             LAST_UPD_TS                    TIMESTAMP NOT NULL
           ) END-EXEC.
      ******************************************************************
      * COBOL DECLARATION FOR TABLE SYNCUST.CUSTOMER                   *
      ******************************************************************
       01  DCLCUSTOMER.
           10 CUST-ID              PIC X(8).
           10 CUST-NAME            PIC X(30).
           10 CUST-STATUS          PIC X(1).
           10 CREDIT-LIMIT         PIC S9(7)V9(2) USAGE COMP-3.
           10 LAST-UPD-TS          PIC X(26).
      ******************************************************************
      * THE NUMBER OF COLUMNS DESCRIBED BY THIS DECLARATION IS 5       *
      ******************************************************************
```
