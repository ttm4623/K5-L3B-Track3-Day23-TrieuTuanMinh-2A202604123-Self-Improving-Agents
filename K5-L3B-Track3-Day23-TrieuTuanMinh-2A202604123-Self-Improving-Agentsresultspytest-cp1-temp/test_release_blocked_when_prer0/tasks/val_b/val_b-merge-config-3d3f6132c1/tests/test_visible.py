import pytest
from minilib import merge_config_log_lines_3d3f6132c1


def test_reported_case():
    assert merge_config_log_lines_3d3f6132c1({'limit': 5}, {'limit': 0}) == {'limit': 0}, 'Kết quả sai hợp đồng'
