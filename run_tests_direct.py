import unittest
import sys

from tests.dataframe.unit.test_session import TestDataframeSession

loader = unittest.TestLoader()
suite = unittest.TestSuite()
# Add specific tests
suite.addTest(TestDataframeSession('test_sql_unaliased_aggregates'))
suite.addTest(TestDataframeSession('test_sql_unaliased_min_and_expression'))

runner = unittest.TextTestRunner(verbosity=2)
result = runner.run(suite)

# Exit with non-zero on failure to be CI-friendly
if not result.wasSuccessful():
    sys.exit(1)
