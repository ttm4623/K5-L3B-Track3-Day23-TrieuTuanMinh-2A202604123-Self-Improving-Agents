import pytest
from minilib import moving_average_invoices_229c54371a


def test_reported_case():
    assert moving_average_invoices_229c54371a([4, 2, 8], 2) == [3.0, 5.0], 'Kết quả sai hợp đồng'
