# Connection and Fetch Notes

Use parameter markers (`?`) with pyodbc, never string formatting, for values supplied to a query. The formatted example lets an attacker alter the SQL syntax; the parameterised query sends the input as data.

Each concurrent worker must own its pyodbc connection and cursor. Connections/cursors are not safe to share across worker threads.

`fetchone()` has the smallest immediate memory cost, `fetchmany(n)` balances round trips and memory, and `fetchall()` can consume substantial memory for a large view result.
