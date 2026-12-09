import pytest
from minilib import chunk_sensor_readings_09ac7d7dec


def test_reported_case():
    assert chunk_sensor_readings_09ac7d7dec([3, 1, 4], 2) == [[3, 1], [4]], 'Kết quả sai hợp đồng'
