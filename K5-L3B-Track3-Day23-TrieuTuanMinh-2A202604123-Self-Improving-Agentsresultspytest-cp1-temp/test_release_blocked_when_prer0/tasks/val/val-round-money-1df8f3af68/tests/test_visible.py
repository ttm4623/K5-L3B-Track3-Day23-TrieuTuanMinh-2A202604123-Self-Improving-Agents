import pytest
from minilib import round_money_orders_1df8f3af68
from decimal import Decimal, ROUND_HALF_UP

def test_reported_case():
    assert round_money_orders_1df8f3af68('2.675', 2) == Decimal('2.68'), 'Kết quả sai hợp đồng'
