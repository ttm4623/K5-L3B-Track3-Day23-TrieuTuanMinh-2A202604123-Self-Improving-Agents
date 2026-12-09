import pytest
from minilib import paginate_orders_0151327ca7


def test_edge_bounds_1():
    assert paginate_orders_0151327ca7([], 4, 2) == [], 'Kết quả sai hợp đồng'

def test_edge_bounds_2():
    assert paginate_orders_0151327ca7([3, 4, 5], 1, 1) == [4], 'Kết quả sai hợp đồng'

def test_edge_bounds_3():
    assert paginate_orders_0151327ca7([9, 3], 2, 4) == [], 'Kết quả sai hợp đồng'

def test_edge_bounds_4():
    with pytest.raises(ValueError):
        paginate_orders_0151327ca7([1], -1, 1)

def test_edge_bounds_5():
    assert paginate_orders_0151327ca7(list(range(9))) == list(range(6)), 'Kết quả sai hợp đồng'
