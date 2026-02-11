import sqlglot
sql = "SELECT MAX(col) FROM (SELECT 1 AS col) t"
try:
    expr = sqlglot.parse_one(sql, read='spark')
    print('Parsed:', expr)
except Exception as e:
    print('Error:', type(e).__name__, e)
