import pytest
from minilib import moving_average_sensor_readings_fb26dc304b


def test_reported_case():
    assert moving_average_sensor_readings_fb26dc304b([4, 2, 8], 2) == [3.0, 5.0], 'Kết quả sai hợp đồng'
