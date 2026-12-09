import pytest
from minilib import paginate_orders_31c2e46cd0


def test_edge_bounds_1():
    assert paginate_orders_31c2e46cd0([], 4, 2) == [], 'Kết quả sai hợp đồng'

def test_edge_bounds_2():
    assert paginate_orders_31c2e46cd0([3, 4, 5], 1, 1) == [4], 'Kết quả sai hợp đồng'

def test_edge_bounds_3():
    assert paginate_orders_31c2e46cd0([9, 3], 2, 4) == [], 'Kết quả sai hợp đồng'

def test_edge_bounds_4():
    with pytest.raises(ValueError):
        paginate_orders_31c2e46cd0([1], -1, 1)

def test_edge_bounds_5():
    assert paginate_orders_31c2e46cd0(list(range(17))) == list(range(14)), 'Kết quả sai hợp đồng'
