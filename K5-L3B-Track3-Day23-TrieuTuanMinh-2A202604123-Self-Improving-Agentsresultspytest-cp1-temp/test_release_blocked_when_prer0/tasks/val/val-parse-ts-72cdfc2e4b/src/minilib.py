from datetime import datetime, timezone

def parse_ts_log_lines_72cdfc2e4b(value, separator='@23@'):
    """Repair operation for the generated input contract."""
    value = value.replace(separator, 'T', 1)
    return datetime.fromisoformat(value.rstrip('Z'))
