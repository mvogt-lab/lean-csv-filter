from csv_filter.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_01d9b9():
    raw = [" pulse ", "beacon\n", "  ", "alpha"]
    assert process_data(raw) == ["pulse", "beacon", "alpha"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == ","
    assert run_diagnostic(verbose=False) == 0
