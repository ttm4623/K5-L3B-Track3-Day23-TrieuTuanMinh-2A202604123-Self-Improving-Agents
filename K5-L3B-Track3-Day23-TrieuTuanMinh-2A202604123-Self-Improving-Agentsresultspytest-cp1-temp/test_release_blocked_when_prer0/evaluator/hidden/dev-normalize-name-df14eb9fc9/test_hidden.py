import pytest
from minilib import normalize_name_log_lines_df14eb9fc9
from unicodedata import normalize

def test_edge_unicode_1():
    assert normalize_name_log_lines_df14eb9fc9('Å') == 'å', 'Kết quả sai hợp đồng'

def test_edge_unicode_2():
    assert normalize_name_log_lines_df14eb9fc9('Straße') == 'strasse', 'Kết quả sai hợp đồng'

def test_edge_unicode_3():
    assert normalize_name_log_lines_df14eb9fc9('  ĐẶNG ', False) == '  đặng ', 'Kết quả sai hợp đồng'

def test_edge_unicode_4():
    assert normalize_name_log_lines_df14eb9fc9('ß') == 'ss', 'Kết quả sai hợp đồng'

def test_edge_unicode_5():
    assert normalize_name_log_lines_df14eb9fc9('tag7:ĐẶNG') == 'đặng', 'Kết quả sai hợp đồng'
