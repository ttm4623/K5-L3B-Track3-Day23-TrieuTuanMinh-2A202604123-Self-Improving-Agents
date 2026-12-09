import pytest
from minilib import normalize_name_sensor_readings_ce7dc18bfe
from unicodedata import normalize

def test_edge_unicode_1():
    assert normalize_name_sensor_readings_ce7dc18bfe('Å') == 'å', 'Kết quả sai hợp đồng'

def test_edge_unicode_2():
    assert normalize_name_sensor_readings_ce7dc18bfe('Straße') == 'strasse', 'Kết quả sai hợp đồng'

def test_edge_unicode_3():
    assert normalize_name_sensor_readings_ce7dc18bfe('  ĐẶNG ', False) == '  đặng ', 'Kết quả sai hợp đồng'

def test_edge_unicode_4():
    assert normalize_name_sensor_readings_ce7dc18bfe('ß') == 'ss', 'Kết quả sai hợp đồng'

def test_edge_unicode_5():
    assert normalize_name_sensor_readings_ce7dc18bfe('tag70:ĐẶNG') == 'đặng', 'Kết quả sai hợp đồng'
