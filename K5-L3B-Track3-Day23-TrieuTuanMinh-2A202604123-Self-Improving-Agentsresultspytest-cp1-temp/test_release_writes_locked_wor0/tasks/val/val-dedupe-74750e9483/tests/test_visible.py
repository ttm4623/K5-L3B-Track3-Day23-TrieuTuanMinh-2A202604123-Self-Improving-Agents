import pytest
from minilib import dedupe_orders_74750e9483


def test_reported_case():
    assert dedupe_orders_74750e9483([6, 1, 6, 3]) == [6, 1, 3], 'Kết quả sai hợp đồng'
