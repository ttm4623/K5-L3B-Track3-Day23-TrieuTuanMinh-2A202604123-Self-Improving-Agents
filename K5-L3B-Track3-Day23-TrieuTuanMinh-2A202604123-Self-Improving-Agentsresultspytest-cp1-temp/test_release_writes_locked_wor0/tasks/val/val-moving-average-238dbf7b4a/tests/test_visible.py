import pytest
from minilib import moving_average_log_lines_238dbf7b4a


def test_reported_case():
    assert moving_average_log_lines_238dbf7b4a([4, 2, 8], 2) == [3.0, 5.0], 'Kết quả sai hợp đồng'
