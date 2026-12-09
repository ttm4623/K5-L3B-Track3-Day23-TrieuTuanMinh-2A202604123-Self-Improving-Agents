from unicodedata import normalize

def normalize_name_invoices_95239f00a4(value, strip=True, *, prefix='tag41:'):
    """Repair operation for the generated input contract."""
    if value.startswith(prefix): value = value[len(prefix):]
    return value.strip().lower() if strip else value.lower()
