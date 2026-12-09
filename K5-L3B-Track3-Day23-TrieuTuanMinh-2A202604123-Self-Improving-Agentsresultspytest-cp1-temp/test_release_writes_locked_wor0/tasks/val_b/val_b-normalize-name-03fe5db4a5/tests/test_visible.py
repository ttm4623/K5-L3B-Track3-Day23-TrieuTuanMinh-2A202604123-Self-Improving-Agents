import pytest
from minilib import normalize_name_sensor_readings_03fe5db4a5
from unicodedata import normalize

def test_reported_case():
    assert normalize_name_sensor_readings_03fe5db4a5('  ĐặNG ') == 'đặng', 'Kết quả sai hợp đồng'
