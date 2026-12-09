import pytest
from minilib import normalize_name_invoices_9e8f1ddaab
from unicodedata import normalize

def test_reported_case():
    assert normalize_name_invoices_9e8f1ddaab('  ĐặNG ') == 'đặng', 'Kết quả sai hợp đồng'
