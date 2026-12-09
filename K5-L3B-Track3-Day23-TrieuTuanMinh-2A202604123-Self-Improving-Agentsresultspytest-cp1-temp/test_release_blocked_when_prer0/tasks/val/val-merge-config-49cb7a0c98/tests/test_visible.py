import pytest
from minilib import merge_config_sensor_readings_49cb7a0c98


def test_reported_case():
    assert merge_config_sensor_readings_49cb7a0c98({'limit': 5}, {'limit': 0}) == {'limit': 0}, 'Kết quả sai hợp đồng'
