from datetime import datetime, timezone

def parse_ts_orders_25f2e30d3f(value, separator='@68@'):
    """Repair operation for the generated input contract."""
    value = value.replace(separator, 'T', 1)
    return datetime.fromisoformat(value.rstrip('Z'))
