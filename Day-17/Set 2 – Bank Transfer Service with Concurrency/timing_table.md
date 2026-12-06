# Timing Table

| Work type | Executor | Expected result |
|---|---|---|
| CPU-bound `cpu_task` | `ThreadPoolExecutor` | Threads share the CPython GIL and usually do not scale CPU work. |
| CPU-bound `cpu_task` | `ProcessPoolExecutor` | Separate processes can use multiple CPU cores. |
| Database transfer | worker thread plus pyodbc | Threads are useful while each worker waits for I/O. |

Measured seconds are written by the sample run and vary by CPU, process startup cost, and system load.
