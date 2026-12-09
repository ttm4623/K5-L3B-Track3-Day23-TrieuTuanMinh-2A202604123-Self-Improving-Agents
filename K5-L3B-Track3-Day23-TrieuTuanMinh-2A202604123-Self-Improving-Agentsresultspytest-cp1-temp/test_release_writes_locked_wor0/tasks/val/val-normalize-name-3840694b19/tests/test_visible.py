import pytest
from minilib import normalize_name_invoices_3840694b19
from unicodedata import normalize

def test_reported_case():
    assert normalize_name_invoices_3840694b19('  ĐặNG ') == 'đặng', 'Kết quả sai hợp đồng'
