import os
import sys

# Prefer workspace `basecode` when available; fallback to hard-coded path for other environments
basecode_path = os.path.join(os.path.dirname(__file__), "..", "basecode")
basecode_path = os.path.abspath(basecode_path)
if basecode_path not in sys.path:
    sys.path.insert(0, basecode_path)

import sqlglot
from sqlglot.dataframe.sql.session import SparkSession

test_sql = "SELECT MAX(col) FROM (SELECT 1 AS col) t"

try:
    spark = SparkSession.builder.getOrCreate()
    df = spark.sql(test_sql)
    print(f"✓ Pass")
except Exception as e:
    print(f"✗ Failed: {type(e).__name__}: {e}")
