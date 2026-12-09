import pytest
from minilib import normalize_name_sensor_readings_ce7dc18bfe
from unicodedata import normalize

def test_reported_case():
    assert normalize_name_sensor_readings_ce7dc18bfe('  ĐặNG ') == 'đặng', 'Kết quả sai hợp đồng'
