import pytest
from minilib import normalize_name_log_lines_172f50970d
from unicodedata import normalize

def test_edge_unicode_1():
    assert normalize_name_log_lines_172f50970d('Å') == 'å', 'Kết quả sai hợp đồng'

def test_edge_unicode_2():
    assert normalize_name_log_lines_172f50970d('Straße') == 'strasse', 'Kết quả sai hợp đồng'

def test_edge_unicode_3():
    assert normalize_name_log_lines_172f50970d('  ĐẶNG ', False) == '  đặng ', 'Kết quả sai hợp đồng'

def test_edge_unicode_4():
    assert normalize_name_log_lines_172f50970d('ß') == 'ss', 'Kết quả sai hợp đồng'

def test_edge_unicode_5():
    assert normalize_name_log_lines_172f50970d('tag63:ĐẶNG') == 'đặng', 'Kết quả sai hợp đồng'
