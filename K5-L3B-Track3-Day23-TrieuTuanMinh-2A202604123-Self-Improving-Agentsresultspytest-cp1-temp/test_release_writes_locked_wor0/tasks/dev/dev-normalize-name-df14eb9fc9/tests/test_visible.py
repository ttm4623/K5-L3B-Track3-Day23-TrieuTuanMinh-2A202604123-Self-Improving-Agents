import pytest
from minilib import normalize_name_log_lines_df14eb9fc9
from unicodedata import normalize

def test_reported_case():
    assert normalize_name_log_lines_df14eb9fc9('  ĐặNG ') == 'đặng', 'Kết quả sai hợp đồng'
