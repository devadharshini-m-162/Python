# `Final` Type-Checker Result

`TAX_RATE` is declared as `Final[float]` in the source. It should be assigned only once.

Running a type checker such as `mypy type_check_example.py` reports an error equivalent to:

```text
Cannot assign to final name "TAX_RATE"
```

Python itself does not enforce `Final` at runtime. It is a typing rule checked by static type-checking tools.

## `__str__` and `__repr__`

`__str__` produces the readable invoice and line descriptions shown in normal output. `__repr__` produces developer-focused representations containing the class name and useful constructor-style details; it is shown with `!r` in the demonstration.
