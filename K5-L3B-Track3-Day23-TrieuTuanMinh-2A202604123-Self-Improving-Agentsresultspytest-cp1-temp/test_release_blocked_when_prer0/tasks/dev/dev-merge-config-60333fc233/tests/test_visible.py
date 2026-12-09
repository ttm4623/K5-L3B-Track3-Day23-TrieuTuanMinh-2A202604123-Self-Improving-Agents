import pytest
from minilib import merge_config_orders_60333fc233


def test_reported_case():
    assert merge_config_orders_60333fc233({'limit': 5}, {'limit': 0}) == {'limit': 0}, 'Kết quả sai hợp đồng'
