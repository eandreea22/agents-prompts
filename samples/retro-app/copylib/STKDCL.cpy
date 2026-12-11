           EXEC SQL DECLARE STK.ITEM TABLE
              ( ITEM_ID            CHAR(10)  NOT NULL,
                QTY                INTEGER   NOT NULL,
                LAST_MOVE          DATE
              ) END-EXEC.
       01  DCLITEM.
           10  H-ID                PIC X(10).
           10  H-QTY               PIC S9(09) COMP.
