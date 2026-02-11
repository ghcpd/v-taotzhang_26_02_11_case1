import traceback
from sqlglot.dataframe.sql.session import SparkSession

sql = "SELECT MAX(col) FROM (SELECT 1 AS col) t"
try:
    spark = SparkSession.builder.getOrCreate()
    df = spark.sql(sql)
    print('Generated SQL:', df.sql(pretty=False, optimize=False)[0])
    print('PASS')
except Exception as e:
    traceback.print_exc()
    print('FAIL:', type(e).__name__, e)
