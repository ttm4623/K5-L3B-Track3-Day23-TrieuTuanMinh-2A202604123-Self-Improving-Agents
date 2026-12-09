import pytest
from minilib import merge_config_sensor_readings_ab1d9cd77f


def test_reported_case():
    assert merge_config_sensor_readings_ab1d9cd77f({'limit': 5}, {'limit': 0}) == {'limit': 0}, 'Kết quả sai hợp đồng'
