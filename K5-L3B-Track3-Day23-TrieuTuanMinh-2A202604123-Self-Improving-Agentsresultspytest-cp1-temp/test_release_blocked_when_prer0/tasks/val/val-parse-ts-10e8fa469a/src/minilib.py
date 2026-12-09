from datetime import datetime, timezone

def parse_ts_log_lines_10e8fa469a(value, separator='@31@'):
    """Repair operation for the generated input contract."""
    value = value.replace(separator, 'T', 1)
    return datetime.fromisoformat(value.rstrip('Z'))
