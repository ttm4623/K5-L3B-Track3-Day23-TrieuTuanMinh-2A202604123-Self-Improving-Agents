import pytest
from minilib import merge_config_sensor_readings_70676c0963


def test_edge_none_1():
    assert merge_config_sensor_readings_70676c0963({'key': 5}, {'key': None}) == {'key': None}, 'Kết quả sai hợp đồng'

def test_edge_none_2():
    assert merge_config_sensor_readings_70676c0963({'limit': 2}, {}, False) == {'limit': 2}, 'Kết quả sai hợp đồng'

def test_edge_none_3():
    assert merge_config_sensor_readings_70676c0963({}, {'limit': None}) == {'limit': None}, 'Kết quả sai hợp đồng'

def test_edge_none_4():
    assert merge_config_sensor_readings_70676c0963({'limit': 6}, {'limit': None}, False) == {'limit': 6}, 'Kết quả sai hợp đồng'

def test_edge_none_5():
    assert merge_config_sensor_readings_70676c0963({'audit_50': 1}, {'audit_50': 2}) == {'audit_50': 1}, 'Kết quả sai hợp đồng'
