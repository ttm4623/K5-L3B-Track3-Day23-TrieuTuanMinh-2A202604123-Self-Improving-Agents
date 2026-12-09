from unicodedata import normalize

def normalize_name_invoices_af7c3eb6af(value, strip=True, *, prefix='tag33:'):
    """Repair operation for the generated input contract."""
    if value.startswith(prefix): value = value[len(prefix):]
    return value.strip().lower() if strip else value.lower()
