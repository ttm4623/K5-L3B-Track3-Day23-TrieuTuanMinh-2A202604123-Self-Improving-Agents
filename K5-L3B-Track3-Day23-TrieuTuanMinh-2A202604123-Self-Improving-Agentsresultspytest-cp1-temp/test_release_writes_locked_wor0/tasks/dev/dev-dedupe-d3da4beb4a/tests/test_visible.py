import pytest
from minilib import dedupe_log_lines_d3da4beb4a


def test_reported_case():
    assert dedupe_log_lines_d3da4beb4a([6, 1, 6, 3]) == [6, 1, 3], 'Kết quả sai hợp đồng'
