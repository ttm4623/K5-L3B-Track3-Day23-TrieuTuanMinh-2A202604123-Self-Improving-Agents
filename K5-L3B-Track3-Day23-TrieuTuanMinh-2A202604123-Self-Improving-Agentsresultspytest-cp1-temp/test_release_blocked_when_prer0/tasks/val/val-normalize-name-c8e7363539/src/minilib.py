from unicodedata import normalize

def normalize_name_invoices_c8e7363539(value, strip=True, *, prefix='tag49:'):
    """Repair operation for the generated input contract."""
    if value.startswith(prefix): value = value[len(prefix):]
    return value.strip().lower() if strip else value.lower()
