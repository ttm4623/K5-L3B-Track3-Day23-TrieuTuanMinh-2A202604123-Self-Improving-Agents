import pytest
from minilib import dedupe_sensor_readings_6d020d37af


def test_reported_case():
    assert dedupe_sensor_readings_6d020d37af([6, 1, 6, 3]) == [6, 1, 3], 'Kết quả sai hợp đồng'
