import pytest
from minilib import paginate_orders_0151327ca7


def test_reported_case():
    assert paginate_orders_0151327ca7([1, 2], 4, 2) == [], 'Kết quả sai hợp đồng'
