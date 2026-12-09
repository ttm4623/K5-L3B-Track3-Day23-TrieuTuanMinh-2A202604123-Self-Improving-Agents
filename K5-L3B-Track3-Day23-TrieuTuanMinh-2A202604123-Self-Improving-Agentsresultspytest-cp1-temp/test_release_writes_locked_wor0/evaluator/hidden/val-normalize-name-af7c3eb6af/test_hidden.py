import pytest
from minilib import normalize_name_invoices_af7c3eb6af
from unicodedata import normalize

def test_edge_unicode_1():
    assert normalize_name_invoices_af7c3eb6af('Å') == 'å', 'Kết quả sai hợp đồng'

def test_edge_unicode_2():
    assert normalize_name_invoices_af7c3eb6af('Straße') == 'strasse', 'Kết quả sai hợp đồng'

def test_edge_unicode_3():
    assert normalize_name_invoices_af7c3eb6af('  ĐẶNG ', False) == '  đặng ', 'Kết quả sai hợp đồng'

def test_edge_unicode_4():
    assert normalize_name_invoices_af7c3eb6af('ß') == 'ss', 'Kết quả sai hợp đồng'

def test_edge_unicode_5():
    assert normalize_name_invoices_af7c3eb6af('tag33:ĐẶNG') == 'đặng', 'Kết quả sai hợp đồng'
