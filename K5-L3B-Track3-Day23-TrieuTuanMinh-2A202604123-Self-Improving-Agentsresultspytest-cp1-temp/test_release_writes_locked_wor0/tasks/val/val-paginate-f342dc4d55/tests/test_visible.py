import pytest
from minilib import paginate_invoices_f342dc4d55


def test_reported_case():
    assert paginate_invoices_f342dc4d55([1, 2], 4, 2) == [], 'Kết quả sai hợp đồng'
