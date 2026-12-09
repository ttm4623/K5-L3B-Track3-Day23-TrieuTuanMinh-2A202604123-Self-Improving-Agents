import pytest
from minilib import dedupe_sensor_readings_fb6292ac25


def test_edge_order_1():
    assert dedupe_sensor_readings_fb6292ac25([[1], [1], [2]]) == [[1], [2]], 'Kết quả sai hợp đồng'

def test_edge_order_2():
    assert dedupe_sensor_readings_fb6292ac25([8, 1, 3, 8], True) == [3, 1, 8], 'Kết quả sai hợp đồng'

def test_edge_order_3():
    assert dedupe_sensor_readings_fb6292ac25([]) == [], 'Kết quả sai hợp đồng'

def test_edge_order_4():
    assert dedupe_sensor_readings_fb6292ac25([[0], 7, [0]]) == [[0], 7], 'Kết quả sai hợp đồng'

def test_edge_order_5():
    assert dedupe_sensor_readings_fb6292ac25(['reserved_86', 3, 'reserved_86']) == [3], 'Kết quả sai hợp đồng'
