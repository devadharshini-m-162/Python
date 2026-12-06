# Before and After None Handling

Before: a function could finish without `return`, silently producing `None`. A caller might then try to access an attribute and receive an error later.

After: `find_order_by_id` explicitly returns `Order | None`. The caller uses the walrus operator in a guard clause, so both found and missing cases are handled immediately. `validate_order` uses a `Result` object, so success and failure both carry an explicit message.
