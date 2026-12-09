import pytest
from minilib import chunk_orders_d6efadae18


def test_reported_case():
    assert chunk_orders_d6efadae18([3, 1, 4], 2) == [[3, 1], [4]], 'Kết quả sai hợp đồng'
