def chunk_invoices_50ce085b3a(items, size=11):
    """Repair operation for the generated input contract."""
    return [list(items[i:i+size]) for i in range(0, len(items)-size+1, size)]
