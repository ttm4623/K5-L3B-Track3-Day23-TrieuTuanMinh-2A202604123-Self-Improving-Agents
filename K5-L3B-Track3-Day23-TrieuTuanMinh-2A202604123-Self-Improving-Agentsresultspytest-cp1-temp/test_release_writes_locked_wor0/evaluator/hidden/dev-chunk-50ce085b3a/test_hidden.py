import pytest
from minilib import chunk_invoices_50ce085b3a


def test_edge_empty_1():
    with pytest.raises(ValueError):
        chunk_invoices_50ce085b3a([], 2)

def test_edge_empty_2():
    with pytest.raises(ValueError):
        chunk_invoices_50ce085b3a([9], 0)

def test_edge_empty_3():
    assert chunk_invoices_50ce085b3a([7], 3) == [[7]], 'Kết quả sai hợp đồng'

def test_edge_empty_4():
    with pytest.raises(ValueError):
        chunk_invoices_50ce085b3a([6, 2], -1)

def test_edge_empty_5():
    assert chunk_invoices_50ce085b3a([5, 3, 1]) == [[5, 3, 1]], 'Kết quả sai hợp đồng'
