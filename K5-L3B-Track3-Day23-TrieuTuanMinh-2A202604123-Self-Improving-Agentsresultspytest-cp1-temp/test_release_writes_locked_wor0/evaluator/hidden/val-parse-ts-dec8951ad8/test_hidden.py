import pytest
from minilib import parse_ts_log_lines_dec8951ad8
from datetime import datetime, timezone

def test_edge_tz_1():
    assert parse_ts_log_lines_dec8951ad8('2025-01-01T01:00:00+02:00') == datetime(2024, 12, 31, 23, tzinfo=timezone.utc), 'Kết quả sai hợp đồng'

def test_edge_tz_2():
    assert parse_ts_log_lines_dec8951ad8('2024-08-01T23:00:00-02:00') == datetime(2024, 8, 2, 1, tzinfo=timezone.utc), 'Kết quả sai hợp đồng'

def test_edge_tz_3():
    result = parse_ts_log_lines_dec8951ad8('2025-03-01T06:00:00')
    assert result == datetime(2025, 3, 1, 6, tzinfo=timezone.utc) and result.tzinfo == timezone.utc, 'Hợp đồng UTC sai'

def test_edge_tz_4():
    assert parse_ts_log_lines_dec8951ad8('2024-02-29T00:00:00Z') == datetime(2024, 2, 29, tzinfo=timezone.utc), 'Kết quả sai hợp đồng'

def test_edge_tz_5():
    assert parse_ts_log_lines_dec8951ad8('2025-02-01@39@01:00:00Z') == datetime(2025, 2, 1, 1, tzinfo=timezone.utc), 'Kết quả sai hợp đồng'
