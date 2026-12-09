import pytest
from minilib import moving_average_log_lines_5a4990d9b5


def test_reported_case():
    assert moving_average_log_lines_5a4990d9b5([4, 2, 8], 2) == [3.0, 5.0], 'Kết quả sai hợp đồng'
