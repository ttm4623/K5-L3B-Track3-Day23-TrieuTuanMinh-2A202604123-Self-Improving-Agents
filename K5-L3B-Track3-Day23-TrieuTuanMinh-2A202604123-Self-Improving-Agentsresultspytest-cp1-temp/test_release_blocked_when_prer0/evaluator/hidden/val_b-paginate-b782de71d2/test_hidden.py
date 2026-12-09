import pytest
from minilib import paginate_log_lines_b782de71d2


def test_edge_bounds_1():
    assert paginate_log_lines_b782de71d2([], 4, 2) == [], 'Kết quả sai hợp đồng'

def test_edge_bounds_2():
    assert paginate_log_lines_b782de71d2([3, 4, 5], 1, 1) == [4], 'Kết quả sai hợp đồng'

def test_edge_bounds_3():
    assert paginate_log_lines_b782de71d2([9, 3], 2, 4) == [], 'Kết quả sai hợp đồng'

def test_edge_bounds_4():
    with pytest.raises(ValueError):
        paginate_log_lines_b782de71d2([1], -1, 1)

def test_edge_bounds_5():
    assert paginate_log_lines_b782de71d2(list(range(80))) == list(range(77)), 'Kết quả sai hợp đồng'
