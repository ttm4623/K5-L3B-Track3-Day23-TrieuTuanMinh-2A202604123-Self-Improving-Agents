import pytest
from minilib import chunk_orders_80304f865c


def test_reported_case():
    assert chunk_orders_80304f865c([3, 1, 4], 2) == [[3, 1], [4]], 'Kết quả sai hợp đồng'
