import pytest
from minilib import chunk_sensor_readings_aca6163b3d


def test_reported_case():
    assert chunk_sensor_readings_aca6163b3d([3, 1, 4], 2) == [[3, 1], [4]], 'Kết quả sai hợp đồng'
