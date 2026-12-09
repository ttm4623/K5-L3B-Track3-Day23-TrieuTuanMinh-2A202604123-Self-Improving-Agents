from unicodedata import normalize

def normalize_name_sensor_readings_03fe5db4a5(value, strip=True, *, prefix='tag78:'):
    """Repair operation for the generated input contract."""
    if value.startswith(prefix): value = value[len(prefix):]
    return value.strip().lower() if strip else value.lower()
