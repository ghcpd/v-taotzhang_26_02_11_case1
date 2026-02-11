# Fix: handle unaliased aggregate expressions in DataFrame session

What I changed
- Ensure select expressions inside automatically-created CTEs always have an alias. Aggregate calls or other expressions without an alias (for example, `SELECT MAX(col)`) previously produced unnamed select items that later caused a parse error when referenced from the outer SELECT.
- Added a unit test (`tests/dataframe/unit/test_session.py::test_sql_select_agg_without_alias`) that reproduces the original failure and verifies the fix.

Why
- Spark allows aggregate expressions without explicit aliases. The DataFrame `spark.sql()` path must accept the same SQL and present a usable DataFrame. Adding deterministic fallback aliases (_col_0, _col_1, ...) for unnamed select items prevents empty identifiers and keeps behavior compatible with Spark.

Notes
- Change is localized to `sqlglot/dataframe/sql/dataframe.py` (CTE creation). Existing behavior and column naming for explicitly aliased expressions are unchanged.
- All tests were run locally and pass.

If you want a different fallback naming scheme (e.g. `max_col`), tell me and I can update it.
