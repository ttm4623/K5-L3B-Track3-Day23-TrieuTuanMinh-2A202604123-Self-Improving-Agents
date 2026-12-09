from unicodedata import normalize

def normalize_name_sensor_readings_ce7dc18bfe(value, strip=True, *, prefix='tag70:'):
    """Repair operation for the generated input contract."""
    if value.startswith(prefix): value = value[len(prefix):]
    return value.strip().lower() if strip else value.lower()
