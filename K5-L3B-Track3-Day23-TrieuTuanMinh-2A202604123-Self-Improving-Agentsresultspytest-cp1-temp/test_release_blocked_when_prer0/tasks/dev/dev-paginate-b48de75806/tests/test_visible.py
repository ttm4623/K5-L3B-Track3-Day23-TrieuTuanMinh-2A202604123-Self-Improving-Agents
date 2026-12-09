import pytest
from minilib import paginate_orders_b48de75806


def test_reported_case():
    assert paginate_orders_b48de75806([1, 2], 4, 2) == [], 'Kết quả sai hợp đồng'
