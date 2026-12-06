# Reconciliation Note

The Python pipeline validates each sale before analytics. A missing price raises `DataQualityError`, is recorded, and does not stop the valid rows from being processed.

For matching SQL results, use the same filter rule for missing prices before aggregation. SQL aggregate functions normally ignore `NULL` numeric values, but a row count can still include them unless the query filters them explicitly.

A plain loop is better than a comprehension when several actions are needed for each record: validation, exception handling, logging, counters, or multiple result collections. A comprehension is best for one clear transformation or filter.
