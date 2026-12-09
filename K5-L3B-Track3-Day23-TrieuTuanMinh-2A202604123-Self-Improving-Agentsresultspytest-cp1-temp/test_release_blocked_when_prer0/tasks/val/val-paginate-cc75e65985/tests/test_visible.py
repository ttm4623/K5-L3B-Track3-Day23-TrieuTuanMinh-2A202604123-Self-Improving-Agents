import pytest
from minilib import paginate_invoices_cc75e65985


def test_reported_case():
    assert paginate_invoices_cc75e65985([1, 2], 4, 2) == [], 'Kết quả sai hợp đồng'
