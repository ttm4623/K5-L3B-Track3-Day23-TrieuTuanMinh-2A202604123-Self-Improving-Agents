import pytest
from minilib import paginate_invoices_0e8af1df35


def test_edge_bounds_1():
    assert paginate_invoices_0e8af1df35([], 4, 2) == [], 'Kết quả sai hợp đồng'

def test_edge_bounds_2():
    assert paginate_invoices_0e8af1df35([3, 4, 5], 1, 1) == [4], 'Kết quả sai hợp đồng'

def test_edge_bounds_3():
    assert paginate_invoices_0e8af1df35([9, 3], 2, 4) == [], 'Kết quả sai hợp đồng'

def test_edge_bounds_4():
    with pytest.raises(ValueError):
        paginate_invoices_0e8af1df35([1], -1, 1)

def test_edge_bounds_5():
    assert paginate_invoices_0e8af1df35(list(range(26))) == list(range(23)), 'Kết quả sai hợp đồng'
