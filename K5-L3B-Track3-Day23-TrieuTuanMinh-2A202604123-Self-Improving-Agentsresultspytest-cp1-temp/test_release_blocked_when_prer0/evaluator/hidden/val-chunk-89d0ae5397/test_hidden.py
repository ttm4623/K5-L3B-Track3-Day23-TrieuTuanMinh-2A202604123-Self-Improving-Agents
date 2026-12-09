import pytest
from minilib import chunk_sensor_readings_89d0ae5397


def test_edge_empty_1():
    with pytest.raises(ValueError):
        chunk_sensor_readings_89d0ae5397([], 2)

def test_edge_empty_2():
    with pytest.raises(ValueError):
        chunk_sensor_readings_89d0ae5397([9], 0)

def test_edge_empty_3():
    assert chunk_sensor_readings_89d0ae5397([7], 3) == [[7]], 'Kết quả sai hợp đồng'

def test_edge_empty_4():
    with pytest.raises(ValueError):
        chunk_sensor_readings_89d0ae5397([6, 2], -1)

def test_edge_empty_5():
    assert chunk_sensor_readings_89d0ae5397([5, 3, 1]) == [[5, 3, 1]], 'Kết quả sai hợp đồng'
