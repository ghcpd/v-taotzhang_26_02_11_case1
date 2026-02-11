# Fix for Aggregate Functions Without Aliases in DataFrame API

## Problem
Valid Spark SQL queries with aggregate functions without aliases (e.g., `SELECT MAX(col)`, `SELECT MIN(col)`) were failing when executed through sqlglot's DataFrame API's `spark.sql()` method. The error was:
```
ParseError: No expression was parsed from ''
```

This occurred because the DataFrame API's internal CTE conversion logic expected all select expressions to have aliases, but aggregate functions without explicit aliases have empty `alias_or_name` values.

## Root Cause
In the `_convert_leaf_to_cte` method in `dataframe.py`, the code does:
```python
sel_columns = df._get_outer_select_columns(cte_expression)
new_expression = new_expression.from_(cte_name).select(
    *[x.alias_or_name for x in sel_columns]
)
```

When `x.alias_or_name` is empty (for expressions without aliases), it attempts to select an empty string `''`, which fails during parsing.

## Solution
Modified the `Column.alias_or_name` property in `column.py` to return the SQL representation of the expression when no alias is present:

```python
@property
def alias_or_name(self) -> str:
    alias = self.expression.alias_or_name
    if alias:
        return alias
    # For expressions without aliases, use the SQL representation
    from sqlglot.dataframe.sql.session import SparkSession
    return self.expression.sql(dialect=SparkSession().dialect)
```

This ensures that expressions like `MAX(col)` get a proper column name `"MAX(col)"` instead of an empty string.

## Testing
The fix was verified with the provided test script `testcase/bug_reproduction_demo_v2.py`, which now passes:
- `SELECT MAX(col) FROM (SELECT 1 AS col) t` works correctly
- The DataFrame API generates appropriate column names for aggregate functions without aliases

## Impact
- ✅ Fixes the issue with aggregate functions without aliases
- ✅ Maintains backward compatibility for expressions with explicit aliases
- ✅ Follows Spark's behavior of auto-generating column names for unaliased expressions
- ✅ No breaking changes to existing functionality