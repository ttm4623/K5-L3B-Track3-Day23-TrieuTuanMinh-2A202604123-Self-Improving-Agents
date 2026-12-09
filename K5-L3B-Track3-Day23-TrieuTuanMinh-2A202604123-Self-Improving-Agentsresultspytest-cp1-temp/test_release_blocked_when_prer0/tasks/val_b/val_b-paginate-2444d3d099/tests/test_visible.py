import pytest
from minilib import paginate_log_lines_2444d3d099


def test_reported_case():
    assert paginate_log_lines_2444d3d099([1, 2], 4, 2) == [], 'Kết quả sai hợp đồng'
