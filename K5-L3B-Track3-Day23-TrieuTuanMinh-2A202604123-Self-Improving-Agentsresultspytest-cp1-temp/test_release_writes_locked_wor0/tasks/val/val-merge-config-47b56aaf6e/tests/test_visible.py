import pytest
from minilib import merge_config_sensor_readings_47b56aaf6e


def test_reported_case():
    assert merge_config_sensor_readings_47b56aaf6e({'limit': 5}, {'limit': 0}) == {'limit': 0}, 'Kết quả sai hợp đồng'
