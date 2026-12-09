import pytest
from minilib import normalize_name_invoices_9e8f1ddaab
from unicodedata import normalize

def test_edge_unicode_1():
    assert normalize_name_invoices_9e8f1ddaab('Å') == 'å', 'Kết quả sai hợp đồng'

def test_edge_unicode_2():
    assert normalize_name_invoices_9e8f1ddaab('Straße') == 'strasse', 'Kết quả sai hợp đồng'

def test_edge_unicode_3():
    assert normalize_name_invoices_9e8f1ddaab('  ĐẶNG ', False) == '  đặng ', 'Kết quả sai hợp đồng'

def test_edge_unicode_4():
    assert normalize_name_invoices_9e8f1ddaab('ß') == 'ss', 'Kết quả sai hợp đồng'

def test_edge_unicode_5():
    assert normalize_name_invoices_9e8f1ddaab('tag57:ĐẶNG') == 'đặng', 'Kết quả sai hợp đồng'
