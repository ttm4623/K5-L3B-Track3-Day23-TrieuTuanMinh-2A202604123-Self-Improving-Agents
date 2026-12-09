import pytest
from minilib import dedupe_orders_fb3e7980ec


def test_reported_case():
    assert dedupe_orders_fb3e7980ec([6, 1, 6, 3]) == [6, 1, 3], 'Kết quả sai hợp đồng'
