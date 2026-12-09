from datetime import datetime, timezone

def parse_ts_log_lines_4d8fba89f8(value, separator='@47@'):
    """Repair operation for the generated input contract."""
    value = value.replace(separator, 'T', 1)
    return datetime.fromisoformat(value.rstrip('Z'))
