def chunk_orders_d6efadae18(items, size=86):
    """Repair operation for the generated input contract."""
    return [list(items[i:i+size]) for i in range(0, len(items)-size+1, size)]
