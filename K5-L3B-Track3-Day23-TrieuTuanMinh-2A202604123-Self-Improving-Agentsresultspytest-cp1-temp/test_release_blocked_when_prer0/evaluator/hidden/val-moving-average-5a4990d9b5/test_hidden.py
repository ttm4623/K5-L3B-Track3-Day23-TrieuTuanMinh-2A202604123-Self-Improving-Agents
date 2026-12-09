import pytest
from minilib import moving_average_log_lines_5a4990d9b5


def test_edge_window_1():
    with pytest.raises(ValueError):
        moving_average_log_lines_5a4990d9b5([], 1)

def test_edge_window_2():
    with pytest.raises(ValueError):
        moving_average_log_lines_5a4990d9b5([2, 3], 3)

def test_edge_window_3():
    assert moving_average_log_lines_5a4990d9b5([10, 20], 2) == [15.0], 'Kết quả sai hợp đồng'

def test_edge_window_4():
    with pytest.raises(ValueError):
        moving_average_log_lines_5a4990d9b5([1], 0)

def test_edge_window_5():
    with pytest.raises(ValueError):
        moving_average_log_lines_5a4990d9b5([5, 3, 1])
