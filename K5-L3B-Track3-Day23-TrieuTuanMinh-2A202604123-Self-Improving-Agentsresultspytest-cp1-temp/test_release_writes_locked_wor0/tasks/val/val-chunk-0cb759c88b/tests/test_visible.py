import pytest
from minilib import chunk_sensor_readings_0cb759c88b


def test_reported_case():
    assert chunk_sensor_readings_0cb759c88b([3, 1, 4], 2) == [[3, 1], [4]], 'Kết quả sai hợp đồng'
