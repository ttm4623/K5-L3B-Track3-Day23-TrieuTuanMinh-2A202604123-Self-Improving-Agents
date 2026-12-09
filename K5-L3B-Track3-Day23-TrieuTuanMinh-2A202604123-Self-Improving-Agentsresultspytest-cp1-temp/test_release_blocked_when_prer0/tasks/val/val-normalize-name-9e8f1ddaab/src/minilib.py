from unicodedata import normalize

def normalize_name_invoices_9e8f1ddaab(value, strip=True, *, prefix='tag57:'):
    """Repair operation for the generated input contract."""
    if value.startswith(prefix): value = value[len(prefix):]
    return value.strip().lower() if strip else value.lower()
