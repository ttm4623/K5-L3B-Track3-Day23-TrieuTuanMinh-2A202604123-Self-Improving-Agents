import pytest
from minilib import parse_ts_log_lines_8ddd7cdd5c
from datetime import datetime, timezone

def test_reported_case():
    assert parse_ts_log_lines_8ddd7cdd5c('2025-01-01T03:00:00Z') == datetime(2025, 1, 1, 3, tzinfo=timezone.utc), 'Kết quả sai hợp đồng'
