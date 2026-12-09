import pytest
from minilib import chunk_orders_cc8e79d689


def test_reported_case():
    assert chunk_orders_cc8e79d689([3, 1, 4], 2) == [[3, 1], [4]], 'Kết quả sai hợp đồng'
