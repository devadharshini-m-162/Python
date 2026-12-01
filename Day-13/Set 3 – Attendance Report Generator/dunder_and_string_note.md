# String Immutability and Dunder Methods

Strings are immutable. Methods such as `strip()`, `upper()`, `split()`, and `replace()` return new values instead of changing the original string. The parser therefore stores cleaned fields in new variables.

`__eq__` defines equality: learners compare by learner ID and courses compare by course code. `__hash__` uses the same identifying field, so equal objects have equal hashes and can be used reliably as dictionary keys or set members.

`__str__` gives a readable display value, while `__repr__` gives a developer-focused representation that shows the class and its key values.
