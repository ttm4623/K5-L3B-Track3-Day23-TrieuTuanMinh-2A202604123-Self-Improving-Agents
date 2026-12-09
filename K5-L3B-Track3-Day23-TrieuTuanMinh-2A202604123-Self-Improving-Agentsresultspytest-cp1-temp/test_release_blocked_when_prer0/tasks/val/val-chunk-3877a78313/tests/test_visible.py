import pytest
from minilib import chunk_sensor_readings_3877a78313


def test_reported_case():
    assert chunk_sensor_readings_3877a78313([3, 1, 4], 2) == [[3, 1], [4]], 'Kết quả sai hợp đồng'
