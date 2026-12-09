import pytest
from minilib import paginate_log_lines_c5a1d6e2f0


def test_reported_case():
    assert paginate_log_lines_c5a1d6e2f0([1, 2], 4, 2) == [], 'Kết quả sai hợp đồng'
