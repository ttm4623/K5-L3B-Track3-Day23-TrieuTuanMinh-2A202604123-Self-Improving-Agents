import pytest
from minilib import dedupe_sensor_readings_6d020d37af


def test_edge_order_1():
    assert dedupe_sensor_readings_6d020d37af([[1], [1], [2]]) == [[1], [2]], 'Kết quả sai hợp đồng'

def test_edge_order_2():
    assert dedupe_sensor_readings_6d020d37af([8, 1, 3, 8], True) == [3, 1, 8], 'Kết quả sai hợp đồng'

def test_edge_order_3():
    assert dedupe_sensor_readings_6d020d37af([]) == [], 'Kết quả sai hợp đồng'

def test_edge_order_4():
    assert dedupe_sensor_readings_6d020d37af([[0], 7, [0]]) == [[0], 7], 'Kết quả sai hợp đồng'

def test_edge_order_5():
    assert dedupe_sensor_readings_6d020d37af(['reserved_66', 3, 'reserved_66']) == [3], 'Kết quả sai hợp đồng'
