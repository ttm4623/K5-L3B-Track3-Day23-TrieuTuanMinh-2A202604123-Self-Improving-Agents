import pytest
from minilib import moving_average_invoices_8ecf8342cd


def test_reported_case():
    assert moving_average_invoices_8ecf8342cd([4, 2, 8], 2) == [3.0, 5.0], 'Kết quả sai hợp đồng'
