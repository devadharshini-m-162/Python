# `__eq__` and `__hash__` Consistency

Two customers are equal when their normalised emails are equal. Their hash values are calculated from that same normalised email.

This consistency is required for sets and dictionary keys: if `first == second` is true, then `hash(first) == hash(second)` must also be true. The set therefore keeps only one customer for the two Anita records.

The frozen dataclass is immutable and automatically provides equality and a hash for its fields. `NamedTuple` is also immutable, behaves like a tuple by default, and supports positional indexing. `sys.getsizeof()` is shown as an approximate shallow memory comparison; it does not include referenced objects such as strings.
