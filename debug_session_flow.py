from sqlglot.dataframe.sql.session import SparkSession
import sqlglot

sql = "SELECT MAX(col) FROM (SELECT 1 AS col) t"
spark = SparkSession.builder.getOrCreate()
print('Dialect:', spark.dialect)
expr = sqlglot.parse_one(sql, read=spark.dialect)
print('Parsed expression:', expr)
print('Select expressions in parsed Select:', [repr(e) for e in expr.expressions])

# Build DataFrame and inspect internal expression
from sqlglot.dataframe.sql.dataframe import DataFrame

df = DataFrame(spark, expr)
print('Initial DataFrame.expression:', df.expression)
cols = df._get_outer_select_columns(df.expression)
print('Outer select columns (alias_or_name):', [c.alias_or_name for c in cols])

# Convert leaf to cte and show the resulting expression and its select expressions
new_df = df._convert_leaf_to_cte()
print('Converted DataFrame.expression:', new_df.expression)
sel_cols = new_df._get_outer_select_columns(new_df.expression)
print('New select columns (alias_or_name):', [c.alias_or_name for c in sel_cols])
print('Final SQL:', new_df.sql(pretty=False, optimize=False)[0])
