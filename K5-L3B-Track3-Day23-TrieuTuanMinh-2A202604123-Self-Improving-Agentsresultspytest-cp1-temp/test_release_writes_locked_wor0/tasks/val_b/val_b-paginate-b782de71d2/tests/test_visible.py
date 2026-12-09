import pytest
from minilib import paginate_log_lines_b782de71d2


def test_reported_case():
    assert paginate_log_lines_b782de71d2([1, 2], 4, 2) == [], 'Kết quả sai hợp đồng'
