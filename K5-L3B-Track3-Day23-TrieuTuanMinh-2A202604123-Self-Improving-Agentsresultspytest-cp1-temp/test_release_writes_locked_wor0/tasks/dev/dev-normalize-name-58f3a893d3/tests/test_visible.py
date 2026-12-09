import pytest
from minilib import normalize_name_log_lines_58f3a893d3
from unicodedata import normalize

def test_reported_case():
    assert normalize_name_log_lines_58f3a893d3('  ĐặNG ') == 'đặng', 'Kết quả sai hợp đồng'
