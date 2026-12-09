import pytest
from minilib import normalize_name_invoices_c8e7363539
from unicodedata import normalize

def test_reported_case():
    assert normalize_name_invoices_c8e7363539('  ĐặNG ') == 'đặng', 'Kết quả sai hợp đồng'
