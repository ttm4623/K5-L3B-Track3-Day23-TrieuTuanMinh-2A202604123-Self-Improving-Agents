import pytest
from minilib import dedupe_sensor_readings_fb6292ac25


def test_reported_case():
    assert dedupe_sensor_readings_fb6292ac25([6, 1, 6, 3]) == [6, 1, 3], 'Kết quả sai hợp đồng'
