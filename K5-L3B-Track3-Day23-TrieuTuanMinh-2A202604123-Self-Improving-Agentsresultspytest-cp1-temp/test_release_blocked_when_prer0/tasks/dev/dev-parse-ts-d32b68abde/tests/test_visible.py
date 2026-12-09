import pytest
from minilib import parse_ts_invoices_d32b68abde
from datetime import datetime, timezone

def test_reported_case():
    assert parse_ts_invoices_d32b68abde('2025-01-01T03:00:00Z') == datetime(2025, 1, 1, 3, tzinfo=timezone.utc), 'Kết quả sai hợp đồng'
