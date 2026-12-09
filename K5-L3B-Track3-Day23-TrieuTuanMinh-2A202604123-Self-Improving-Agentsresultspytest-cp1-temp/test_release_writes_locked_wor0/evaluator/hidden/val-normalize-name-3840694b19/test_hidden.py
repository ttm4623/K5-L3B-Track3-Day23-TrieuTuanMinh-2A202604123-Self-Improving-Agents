import pytest
from minilib import normalize_name_invoices_3840694b19
from unicodedata import normalize

def test_edge_unicode_1():
    assert normalize_name_invoices_3840694b19('Å') == 'å', 'Kết quả sai hợp đồng'

def test_edge_unicode_2():
    assert normalize_name_invoices_3840694b19('Straße') == 'strasse', 'Kết quả sai hợp đồng'

def test_edge_unicode_3():
    assert normalize_name_invoices_3840694b19('  ĐẶNG ', False) == '  đặng ', 'Kết quả sai hợp đồng'

def test_edge_unicode_4():
    assert normalize_name_invoices_3840694b19('ß') == 'ss', 'Kết quả sai hợp đồng'

def test_edge_unicode_5():
    assert normalize_name_invoices_3840694b19('tag25:ĐẶNG') == 'đặng', 'Kết quả sai hợp đồng'
