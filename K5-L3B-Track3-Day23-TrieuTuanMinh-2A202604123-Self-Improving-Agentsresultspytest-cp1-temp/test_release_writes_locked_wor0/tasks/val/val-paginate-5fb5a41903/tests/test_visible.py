import pytest
from minilib import paginate_invoices_5fb5a41903


def test_reported_case():
    assert paginate_invoices_5fb5a41903([1, 2], 4, 2) == [], 'Kết quả sai hợp đồng'
