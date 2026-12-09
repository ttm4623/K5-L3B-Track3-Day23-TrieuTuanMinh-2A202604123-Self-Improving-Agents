from datetime import datetime, timezone

def parse_ts_orders_ddf1c2126c(value, separator='@88@'):
    """Repair operation for the generated input contract."""
    value = value.replace(separator, 'T', 1)
    return datetime.fromisoformat(value.rstrip('Z'))
