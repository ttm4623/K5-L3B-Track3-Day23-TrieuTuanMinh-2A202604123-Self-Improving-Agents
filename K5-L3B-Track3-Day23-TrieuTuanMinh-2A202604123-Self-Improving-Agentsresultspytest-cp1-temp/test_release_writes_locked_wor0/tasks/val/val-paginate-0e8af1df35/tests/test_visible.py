import pytest
from minilib import paginate_invoices_0e8af1df35


def test_reported_case():
    assert paginate_invoices_0e8af1df35([1, 2], 4, 2) == [], 'Kết quả sai hợp đồng'
