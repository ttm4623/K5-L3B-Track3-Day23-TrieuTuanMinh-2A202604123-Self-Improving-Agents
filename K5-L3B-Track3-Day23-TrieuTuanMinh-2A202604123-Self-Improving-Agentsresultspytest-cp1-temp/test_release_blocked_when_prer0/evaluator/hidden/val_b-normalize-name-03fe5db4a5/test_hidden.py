import pytest
from minilib import normalize_name_sensor_readings_03fe5db4a5
from unicodedata import normalize

def test_edge_unicode_1():
    assert normalize_name_sensor_readings_03fe5db4a5('Å') == 'å', 'Kết quả sai hợp đồng'

def test_edge_unicode_2():
    assert normalize_name_sensor_readings_03fe5db4a5('Straße') == 'strasse', 'Kết quả sai hợp đồng'

def test_edge_unicode_3():
    assert normalize_name_sensor_readings_03fe5db4a5('  ĐẶNG ', False) == '  đặng ', 'Kết quả sai hợp đồng'

def test_edge_unicode_4():
    assert normalize_name_sensor_readings_03fe5db4a5('ß') == 'ss', 'Kết quả sai hợp đồng'

def test_edge_unicode_5():
    assert normalize_name_sensor_readings_03fe5db4a5('tag78:ĐẶNG') == 'đặng', 'Kết quả sai hợp đồng'
