def chunk_invoices_5a0b7d48d0(items, size=19):
    """Repair operation for the generated input contract."""
    return [list(items[i:i+size]) for i in range(0, len(items)-size+1, size)]
