import pytest
from minilib import chunk_invoices_f227677edf


def test_reported_case():
    assert chunk_invoices_f227677edf([3, 1, 4], 2) == [[3, 1], [4]], 'Kết quả sai hợp đồng'
