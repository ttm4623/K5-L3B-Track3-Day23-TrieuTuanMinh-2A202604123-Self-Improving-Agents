import pytest
from minilib import normalize_name_invoices_95239f00a4
from unicodedata import normalize

def test_reported_case():
    assert normalize_name_invoices_95239f00a4('  ĐặNG ') == 'đặng', 'Kết quả sai hợp đồng'
