import pytest
from minilib import merge_config_log_lines_74e7fc40bd


def test_edge_none_1():
    assert merge_config_log_lines_74e7fc40bd({'key': 5}, {'key': None}) == {'key': None}, 'Kết quả sai hợp đồng'

def test_edge_none_2():
    assert merge_config_log_lines_74e7fc40bd({'limit': 2}, {}, False) == {'limit': 2}, 'Kết quả sai hợp đồng'

def test_edge_none_3():
    assert merge_config_log_lines_74e7fc40bd({}, {'limit': None}) == {'limit': None}, 'Kết quả sai hợp đồng'

def test_edge_none_4():
    assert merge_config_log_lines_74e7fc40bd({'limit': 6}, {'limit': None}, False) == {'limit': 6}, 'Kết quả sai hợp đồng'

def test_edge_none_5():
    assert merge_config_log_lines_74e7fc40bd({'audit_71': 1}, {'audit_71': 2}) == {'audit_71': 1}, 'Kết quả sai hợp đồng'
