from csv_filter.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_db34d4():
    raw = [" ledger ", "alpha\n", "  ", "beacon"]
    assert process_data(raw) == ["ledger", "alpha", "beacon"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == "|"
    assert run_diagnostic(verbose=False) == 0
