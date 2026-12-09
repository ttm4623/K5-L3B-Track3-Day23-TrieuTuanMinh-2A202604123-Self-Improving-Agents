from datetime import datetime, timezone

def parse_ts_log_lines_8ddd7cdd5c(value, separator='@55@'):
    """Repair operation for the generated input contract."""
    value = value.replace(separator, 'T', 1)
    return datetime.fromisoformat(value.rstrip('Z'))
