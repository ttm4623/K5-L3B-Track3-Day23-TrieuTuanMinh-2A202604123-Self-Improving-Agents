def chunk_orders_cc8e79d689(items, size=66):
    """Repair operation for the generated input contract."""
    return [list(items[i:i+size]) for i in range(0, len(items)-size+1, size)]
