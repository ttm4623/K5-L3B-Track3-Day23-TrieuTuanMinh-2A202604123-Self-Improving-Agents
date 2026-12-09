import pytest
from minilib import normalize_name_invoices_af7c3eb6af
from unicodedata import normalize

def test_reported_case():
    assert normalize_name_invoices_af7c3eb6af('  ĐặNG ') == 'đặng', 'Kết quả sai hợp đồng'
