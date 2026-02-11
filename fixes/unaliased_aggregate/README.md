# Fix: Unaliased Aggregate Expressions in DataFrame `spark.sql()`

Summary
- Problem: `spark.sql()` raised `ParseError: No expression was parsed from ''` for queries that included aggregate functions (e.g. `SELECT MAX(col)`) without an alias. The parser was receiving empty strings when internal code relied on `alias_or_name` for select items.
- Fix: When a select expression has no alias, `Column.alias_or_name` now returns the SQL text of the expression (rendered with the session dialect) instead of an empty string. This prevents passing empty strings to the parser and preserves the expression as the select item (e.g. `MAX(col)`).

Why this fixes the issue
- The parser (`sqlglot.parse_one`) raises an error on empty input. Previously unaliased expressions produced empty names (`''`) and were forwarded to the parser, triggering the error. Using the expression's SQL text yields a valid expression (e.g. `MAX(col)`), which parses correctly.

Files changed
- `sqlglot/dataframe/sql/column.py`: `Column.alias_or_name` now returns the expression SQL if no alias is present.
- `tests/dataframe/unit/test_session.py`: Added tests `test_sql_unaliased_aggregates` and `test_sql_unaliased_min_and_expression` that exercise `spark.sql()` with unaliased aggregate and expression select items.
- `sqlglot/dataframe/README.md`: Added a note describing the bug and the fix.

How to run tests locally
1. Create a virtual environment and install dev dependencies (if any):
   python -m venv .venv
   .venv\Scripts\activate
   pip install -e .[test]

2. Run the new tests:
   pytest -q tests/dataframe/unit/test_session.py::TestDataframeSession::test_sql_unaliased_aggregates \
          tests/dataframe/unit/test_session.py::TestDataframeSession::test_sql_unaliased_min_and_expression

If all tests pass, the fix is validated.
