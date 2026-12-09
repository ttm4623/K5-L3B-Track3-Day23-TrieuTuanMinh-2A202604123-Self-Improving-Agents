from datetime import datetime, timezone

def parse_ts_invoices_b7b6d0efe8(value, separator='@61@'):
    """Repair operation for the generated input contract."""
    value = value.replace(separator, 'T', 1)
    return datetime.fromisoformat(value.rstrip('Z'))
