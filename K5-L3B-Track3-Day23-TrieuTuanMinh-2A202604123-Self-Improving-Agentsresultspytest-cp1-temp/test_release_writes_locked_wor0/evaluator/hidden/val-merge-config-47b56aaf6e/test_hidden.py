import pytest
from minilib import merge_config_sensor_readings_47b56aaf6e


def test_edge_none_1():
    assert merge_config_sensor_readings_47b56aaf6e({'key': 5}, {'key': None}) == {'key': None}, 'Kết quả sai hợp đồng'

def test_edge_none_2():
    assert merge_config_sensor_readings_47b56aaf6e({'limit': 2}, {}, False) == {'limit': 2}, 'Kết quả sai hợp đồng'

def test_edge_none_3():
    assert merge_config_sensor_readings_47b56aaf6e({}, {'limit': None}) == {'limit': None}, 'Kết quả sai hợp đồng'

def test_edge_none_4():
    assert merge_config_sensor_readings_47b56aaf6e({'limit': 6}, {'limit': None}, False) == {'limit': 6}, 'Kết quả sai hợp đồng'

def test_edge_none_5():
    assert merge_config_sensor_readings_47b56aaf6e({'audit_26': 1}, {'audit_26': 2}) == {'audit_26': 1}, 'Kết quả sai hợp đồng'
