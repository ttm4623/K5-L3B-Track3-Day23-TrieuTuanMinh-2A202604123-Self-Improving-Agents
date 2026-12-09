import pytest
from minilib import dedupe_orders_fb3e7980ec


def test_edge_order_1():
    assert dedupe_orders_fb3e7980ec([[1], [1], [2]]) == [[1], [2]], 'Kết quả sai hợp đồng'

def test_edge_order_2():
    assert dedupe_orders_fb3e7980ec([8, 1, 3, 8], True) == [3, 1, 8], 'Kết quả sai hợp đồng'

def test_edge_order_3():
    assert dedupe_orders_fb3e7980ec([]) == [], 'Kết quả sai hợp đồng'

def test_edge_order_4():
    assert dedupe_orders_fb3e7980ec([[0], 7, [0]]) == [[0], 7], 'Kết quả sai hợp đồng'

def test_edge_order_5():
    assert dedupe_orders_fb3e7980ec(['reserved_52', 3, 'reserved_52']) == [3], 'Kết quả sai hợp đồng'
