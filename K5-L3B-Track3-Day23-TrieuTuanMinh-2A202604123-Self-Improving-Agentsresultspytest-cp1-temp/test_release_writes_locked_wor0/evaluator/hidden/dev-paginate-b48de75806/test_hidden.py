import pytest
from minilib import paginate_orders_b48de75806


def test_edge_bounds_1():
    assert paginate_orders_b48de75806([], 4, 2) == [], 'Kết quả sai hợp đồng'

def test_edge_bounds_2():
    assert paginate_orders_b48de75806([3, 4, 5], 1, 1) == [4], 'Kết quả sai hợp đồng'

def test_edge_bounds_3():
    assert paginate_orders_b48de75806([9, 3], 2, 4) == [], 'Kết quả sai hợp đồng'

def test_edge_bounds_4():
    with pytest.raises(ValueError):
        paginate_orders_b48de75806([1], -1, 1)

def test_edge_bounds_5():
    assert paginate_orders_b48de75806(list(range(25))) == list(range(22)), 'Kết quả sai hợp đồng'
