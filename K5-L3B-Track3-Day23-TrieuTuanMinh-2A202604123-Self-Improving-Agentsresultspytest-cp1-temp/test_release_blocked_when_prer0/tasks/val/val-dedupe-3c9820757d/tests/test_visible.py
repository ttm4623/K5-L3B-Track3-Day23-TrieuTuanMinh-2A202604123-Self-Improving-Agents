import pytest
from minilib import dedupe_orders_3c9820757d


def test_reported_case():
    assert dedupe_orders_3c9820757d([6, 1, 6, 3]) == [6, 1, 3], 'Kết quả sai hợp đồng'
