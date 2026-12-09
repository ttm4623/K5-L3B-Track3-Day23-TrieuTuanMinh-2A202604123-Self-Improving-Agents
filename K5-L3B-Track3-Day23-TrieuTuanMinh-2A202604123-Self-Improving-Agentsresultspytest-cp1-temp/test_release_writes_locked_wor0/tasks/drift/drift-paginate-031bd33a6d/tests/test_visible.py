import pytest
from minilib import paginate_log_lines_031bd33a6d


def test_reported_case():
    assert paginate_log_lines_031bd33a6d([1, 2], 4, 2) == [], 'Kết quả sai hợp đồng'
