from datetime import datetime, timezone

def parse_ts_orders_4933113c3f(value, separator='@76@'):
    """Repair operation for the generated input contract."""
    value = value.replace(separator, 'T', 1)
    return datetime.fromisoformat(value.rstrip('Z'))
