import pytest
from minilib import parse_ts_log_lines_dec8951ad8
from datetime import datetime, timezone

def test_reported_case():
    assert parse_ts_log_lines_dec8951ad8('2025-01-01T03:00:00Z') == datetime(2025, 1, 1, 3, tzinfo=timezone.utc), 'Kết quả sai hợp đồng'
