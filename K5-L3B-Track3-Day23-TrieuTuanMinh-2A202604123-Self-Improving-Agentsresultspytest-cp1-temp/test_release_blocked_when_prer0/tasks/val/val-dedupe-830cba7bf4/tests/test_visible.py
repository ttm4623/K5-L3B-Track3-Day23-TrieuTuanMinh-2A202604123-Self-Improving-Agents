import pytest
from minilib import dedupe_orders_830cba7bf4


def test_reported_case():
    assert dedupe_orders_830cba7bf4([6, 1, 6, 3]) == [6, 1, 3], 'Kết quả sai hợp đồng'
