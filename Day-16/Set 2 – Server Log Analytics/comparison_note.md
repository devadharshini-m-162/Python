# Comprehension versus Explicit Loop

The list comprehension is concise for a direct filter and is usually easy to read when the expression is simple. It creates the result list immediately.

The explicit loop is longer but is clearer when error handling, logging, multiple steps, or debugging are needed inside the loop.

For very large inputs, a generator expression is more memory-efficient when the program can process one record at a time. This assignment creates a 100,000-record in-memory comparison so that both filtering approaches return the same count.
