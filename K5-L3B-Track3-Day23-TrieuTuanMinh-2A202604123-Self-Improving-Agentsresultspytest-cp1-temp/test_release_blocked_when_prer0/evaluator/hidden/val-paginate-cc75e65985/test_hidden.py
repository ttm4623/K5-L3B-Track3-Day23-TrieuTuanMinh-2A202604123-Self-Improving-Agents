import pytest
from minilib import paginate_invoices_cc75e65985


def test_edge_bounds_1():
    assert paginate_invoices_cc75e65985([], 4, 2) == [], 'Kết quả sai hợp đồng'

def test_edge_bounds_2():
    assert paginate_invoices_cc75e65985([3, 4, 5], 1, 1) == [4], 'Kết quả sai hợp đồng'

def test_edge_bounds_3():
    assert paginate_invoices_cc75e65985([9, 3], 2, 4) == [], 'Kết quả sai hợp đồng'

def test_edge_bounds_4():
    with pytest.raises(ValueError):
        paginate_invoices_cc75e65985([1], -1, 1)

def test_edge_bounds_5():
    assert paginate_invoices_cc75e65985(list(range(50))) == list(range(47)), 'Kết quả sai hợp đồng'
