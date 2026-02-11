import pytest

if __name__ == '__main__':
    # Run the dataframe unit session tests added for unaliased aggregates
    exit_code = pytest.main([
        'tests/dataframe/unit/test_session.py::TestDataframeSession::test_sql_unaliased_aggregates',
        'tests/dataframe/unit/test_session.py::TestDataframeSession::test_sql_unaliased_min_and_expression',
        '-q'
    ])
    print('Exit code:', exit_code)
    raise SystemExit(exit_code)
