import pytest
from minilib import moving_average_sensor_readings_67f4d2b7bd


def test_reported_case():
    assert moving_average_sensor_readings_67f4d2b7bd([4, 2, 8], 2) == [3.0, 5.0], 'Kết quả sai hợp đồng'
