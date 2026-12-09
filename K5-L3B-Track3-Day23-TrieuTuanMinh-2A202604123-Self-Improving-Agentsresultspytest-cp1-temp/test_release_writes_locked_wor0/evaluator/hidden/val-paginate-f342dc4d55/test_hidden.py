import pytest
from minilib import paginate_invoices_f342dc4d55


def test_edge_bounds_1():
    assert paginate_invoices_f342dc4d55([], 4, 2) == [], 'Kết quả sai hợp đồng'

def test_edge_bounds_2():
    assert paginate_invoices_f342dc4d55([3, 4, 5], 1, 1) == [4], 'Kết quả sai hợp đồng'

def test_edge_bounds_3():
    assert paginate_invoices_f342dc4d55([9, 3], 2, 4) == [], 'Kết quả sai hợp đồng'

def test_edge_bounds_4():
    with pytest.raises(ValueError):
        paginate_invoices_f342dc4d55([1], -1, 1)

def test_edge_bounds_5():
    assert paginate_invoices_f342dc4d55(list(range(42))) == list(range(39)), 'Kết quả sai hợp đồng'
