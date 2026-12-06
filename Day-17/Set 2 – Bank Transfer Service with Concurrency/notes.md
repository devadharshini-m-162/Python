# Threads, GIL, and Transfers

Threads help I/O-bound work because a thread waiting for network or database I/O can release execution time to another thread. In CPython, CPU-bound Python bytecode is constrained by the GIL, so `ProcessPoolExecutor` can provide better CPU parallelism at the cost of process overhead.

The balance example has a race condition when a read-modify-write operation is shared. A `Lock` protects that critical section. Database transfers need a transaction rather than only a Python lock because multiple processes or services can access the same database.
