import pytest
from minilib import round_money_orders_8efec29567
from decimal import Decimal, ROUND_HALF_UP

def test_edge_rounding_1():
    assert round_money_orders_8efec29567('-1.005', 2) == Decimal('-1.01'), 'Kết quả sai hợp đồng'

def test_edge_rounding_2():
    assert round_money_orders_8efec29567('1.0005', 3) == Decimal('1.001'), 'Kết quả sai hợp đồng'

def test_edge_rounding_3():
    assert round_money_orders_8efec29567('90071992547409.015', 2) == Decimal('90071992547409.02'), 'Kết quả sai hợp đồng'

def test_edge_rounding_4():
    assert round_money_orders_8efec29567('0.5', 0) == Decimal('1'), 'Kết quả sai hợp đồng'

def test_edge_rounding_5():
    assert round_money_orders_8efec29567('') == Decimal('40.00'), 'Kết quả sai hợp đồng'
