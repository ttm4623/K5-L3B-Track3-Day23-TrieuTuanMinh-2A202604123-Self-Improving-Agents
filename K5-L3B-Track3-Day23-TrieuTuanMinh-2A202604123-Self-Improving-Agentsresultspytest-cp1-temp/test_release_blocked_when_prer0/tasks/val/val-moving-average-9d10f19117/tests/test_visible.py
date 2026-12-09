import pytest
from minilib import moving_average_log_lines_9d10f19117


def test_reported_case():
    assert moving_average_log_lines_9d10f19117([4, 2, 8], 2) == [3.0, 5.0], 'Kết quả sai hợp đồng'
