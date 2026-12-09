import pytest
from minilib import dedupe_log_lines_8b4a15e2ea


def test_reported_case():
    assert dedupe_log_lines_8b4a15e2ea([6, 1, 6, 3]) == [6, 1, 3], 'Kết quả sai hợp đồng'
