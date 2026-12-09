import pytest
from minilib import dedupe_orders_3c9820757d


def test_edge_order_1():
    assert dedupe_orders_3c9820757d([[1], [1], [2]]) == [[1], [2]], 'Kết quả sai hợp đồng'

def test_edge_order_2():
    assert dedupe_orders_3c9820757d([8, 1, 3, 8], True) == [3, 1, 8], 'Kết quả sai hợp đồng'

def test_edge_order_3():
    assert dedupe_orders_3c9820757d([]) == [], 'Kết quả sai hợp đồng'

def test_edge_order_4():
    assert dedupe_orders_3c9820757d([[0], 7, [0]]) == [[0], 7], 'Kết quả sai hợp đồng'

def test_edge_order_5():
    assert dedupe_orders_3c9820757d(['reserved_44', 3, 'reserved_44']) == [3], 'Kết quả sai hợp đồng'
