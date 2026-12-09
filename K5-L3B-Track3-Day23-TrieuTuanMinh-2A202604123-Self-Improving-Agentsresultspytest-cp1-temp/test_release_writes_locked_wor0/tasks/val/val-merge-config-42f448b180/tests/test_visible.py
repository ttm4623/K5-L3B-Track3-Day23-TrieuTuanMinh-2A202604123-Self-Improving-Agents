import pytest
from minilib import merge_config_sensor_readings_42f448b180


def test_reported_case():
    assert merge_config_sensor_readings_42f448b180({'limit': 5}, {'limit': 0}) == {'limit': 0}, 'Kết quả sai hợp đồng'
