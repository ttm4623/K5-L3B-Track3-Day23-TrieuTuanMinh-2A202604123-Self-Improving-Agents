from datetime import datetime, timezone

def parse_ts_invoices_fb5cc46f29(value, separator='@13@'):
    """Repair operation for the generated input contract."""
    value = value.replace(separator, 'T', 1)
    return datetime.fromisoformat(value.rstrip('Z'))
