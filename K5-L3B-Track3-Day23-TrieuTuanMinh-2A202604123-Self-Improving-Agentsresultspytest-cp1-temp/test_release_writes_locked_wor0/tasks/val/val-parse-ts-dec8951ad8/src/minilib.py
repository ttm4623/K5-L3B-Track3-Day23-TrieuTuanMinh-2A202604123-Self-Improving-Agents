from datetime import datetime, timezone

def parse_ts_log_lines_dec8951ad8(value, separator='@39@'):
    """Repair operation for the generated input contract."""
    value = value.replace(separator, 'T', 1)
    return datetime.fromisoformat(value.rstrip('Z'))
