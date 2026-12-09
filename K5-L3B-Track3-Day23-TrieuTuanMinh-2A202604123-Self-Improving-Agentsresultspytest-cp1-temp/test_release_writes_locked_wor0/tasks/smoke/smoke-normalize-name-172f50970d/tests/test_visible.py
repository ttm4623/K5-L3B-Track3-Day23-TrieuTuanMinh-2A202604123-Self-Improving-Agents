import pytest
from minilib import normalize_name_log_lines_172f50970d
from unicodedata import normalize

def test_reported_case():
    assert normalize_name_log_lines_172f50970d('  ĐặNG ') == 'đặng', 'Kết quả sai hợp đồng'
