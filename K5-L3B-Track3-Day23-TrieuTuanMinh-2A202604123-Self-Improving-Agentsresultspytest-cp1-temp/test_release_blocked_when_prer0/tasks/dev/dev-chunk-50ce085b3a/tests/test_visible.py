import pytest
from minilib import chunk_invoices_50ce085b3a


def test_reported_case():
    assert chunk_invoices_50ce085b3a([3, 1, 4], 2) == [[3, 1], [4]], 'Kết quả sai hợp đồng'
