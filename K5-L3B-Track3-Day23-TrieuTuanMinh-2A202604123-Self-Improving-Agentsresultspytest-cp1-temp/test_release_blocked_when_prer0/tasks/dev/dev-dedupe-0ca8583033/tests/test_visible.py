import pytest
from minilib import dedupe_log_lines_0ca8583033


def test_reported_case():
    assert dedupe_log_lines_0ca8583033([6, 1, 6, 3]) == [6, 1, 3], 'Kết quả sai hợp đồng'
