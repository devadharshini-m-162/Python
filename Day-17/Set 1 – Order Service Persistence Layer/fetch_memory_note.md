# Fetch Methods and Memory

`fetchone()` holds one row and uses the least memory. `fetchmany(n)` holds a bounded batch and is useful for streaming pages. `fetchall()` loads every result row at once and is simplest but can consume substantial memory for a large view.

The DAO uses parameter placeholders instead of string interpolation. A value such as `1 OR 1=1` is treated as data rather than executable SQL. Each worker in `ThreadPoolExecutor` creates and closes its own connection because pyodbc cursors and connections should not be shared between concurrent tasks.
