import pytest
from minilib import normalize_name_log_lines_58f3a893d3
from unicodedata import normalize

def test_edge_unicode_1():
    assert normalize_name_log_lines_58f3a893d3('Å') == 'å', 'Kết quả sai hợp đồng'

def test_edge_unicode_2():
    assert normalize_name_log_lines_58f3a893d3('Straße') == 'strasse', 'Kết quả sai hợp đồng'

def test_edge_unicode_3():
    assert normalize_name_log_lines_58f3a893d3('  ĐẶNG ', False) == '  đặng ', 'Kết quả sai hợp đồng'

def test_edge_unicode_4():
    assert normalize_name_log_lines_58f3a893d3('ß') == 'ss', 'Kết quả sai hợp đồng'

def test_edge_unicode_5():
    assert normalize_name_log_lines_58f3a893d3('tag15:ĐẶNG') == 'đặng', 'Kết quả sai hợp đồng'
