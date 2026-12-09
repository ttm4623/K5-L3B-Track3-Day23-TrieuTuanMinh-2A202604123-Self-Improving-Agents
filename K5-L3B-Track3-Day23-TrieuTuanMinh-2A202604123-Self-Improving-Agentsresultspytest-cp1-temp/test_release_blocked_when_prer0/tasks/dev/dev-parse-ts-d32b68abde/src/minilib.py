from datetime import datetime, timezone

def parse_ts_invoices_d32b68abde(value, separator='@5@'):
    """Repair operation for the generated input contract."""
    value = value.replace(separator, 'T', 1)
    return datetime.fromisoformat(value.rstrip('Z'))
