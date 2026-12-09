import pytest
from minilib import normalize_name_invoices_95239f00a4
from unicodedata import normalize

def test_edge_unicode_1():
    assert normalize_name_invoices_95239f00a4('Å') == 'å', 'Kết quả sai hợp đồng'

def test_edge_unicode_2():
    assert normalize_name_invoices_95239f00a4('Straße') == 'strasse', 'Kết quả sai hợp đồng'

def test_edge_unicode_3():
    assert normalize_name_invoices_95239f00a4('  ĐẶNG ', False) == '  đặng ', 'Kết quả sai hợp đồng'

def test_edge_unicode_4():
    assert normalize_name_invoices_95239f00a4('ß') == 'ss', 'Kết quả sai hợp đồng'

def test_edge_unicode_5():
    assert normalize_name_invoices_95239f00a4('tag41:ĐẶNG') == 'đặng', 'Kết quả sai hợp đồng'
