import pytest
from minilib import moving_average_log_lines_6936d479a1


def test_edge_window_1():
    with pytest.raises(ValueError):
        moving_average_log_lines_6936d479a1([], 1)

def test_edge_window_2():
    with pytest.raises(ValueError):
        moving_average_log_lines_6936d479a1([2, 3], 3)

def test_edge_window_3():
    assert moving_average_log_lines_6936d479a1([10, 20], 2) == [15.0], 'Kết quả sai hợp đồng'

def test_edge_window_4():
    with pytest.raises(ValueError):
        moving_average_log_lines_6936d479a1([1], 0)

def test_edge_window_5():
    with pytest.raises(ValueError):
        moving_average_log_lines_6936d479a1([5, 3, 1])
