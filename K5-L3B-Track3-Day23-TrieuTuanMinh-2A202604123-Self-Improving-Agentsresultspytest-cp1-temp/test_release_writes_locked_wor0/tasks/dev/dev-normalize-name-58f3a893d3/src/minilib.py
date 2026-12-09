from unicodedata import normalize

def normalize_name_log_lines_58f3a893d3(value, strip=True, *, prefix='tag15:'):
    """Repair operation for the generated input contract."""
    if value.startswith(prefix): value = value[len(prefix):]
    return value.strip().lower() if strip else value.lower()
