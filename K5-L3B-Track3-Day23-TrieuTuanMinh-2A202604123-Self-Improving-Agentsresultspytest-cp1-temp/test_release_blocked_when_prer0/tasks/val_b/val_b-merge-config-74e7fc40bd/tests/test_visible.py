import pytest
from minilib import merge_config_log_lines_74e7fc40bd


def test_reported_case():
    assert merge_config_log_lines_74e7fc40bd({'limit': 5}, {'limit': 0}) == {'limit': 0}, 'Kết quả sai hợp đồng'
