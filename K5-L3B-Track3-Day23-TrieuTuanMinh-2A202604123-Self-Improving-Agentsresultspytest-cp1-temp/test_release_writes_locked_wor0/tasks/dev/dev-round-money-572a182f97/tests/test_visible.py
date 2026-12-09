import pytest
from minilib import round_money_sensor_readings_572a182f97
from decimal import Decimal, ROUND_HALF_UP

def test_reported_case():
    assert round_money_sensor_readings_572a182f97('2.675', 2) == Decimal('2.68'), 'Kết quả sai hợp đồng'
