import pytest
from minilib import paginate_orders_31c2e46cd0


def test_reported_case():
    assert paginate_orders_31c2e46cd0([1, 2], 4, 2) == [], 'Kết quả sai hợp đồng'
