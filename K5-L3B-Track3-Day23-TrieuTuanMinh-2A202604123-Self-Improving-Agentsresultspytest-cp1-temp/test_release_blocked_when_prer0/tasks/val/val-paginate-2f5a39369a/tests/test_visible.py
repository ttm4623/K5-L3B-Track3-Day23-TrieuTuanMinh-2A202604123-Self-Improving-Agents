import pytest
from minilib import paginate_invoices_2f5a39369a


def test_reported_case():
    assert paginate_invoices_2f5a39369a([1, 2], 4, 2) == [], 'Kết quả sai hợp đồng'
