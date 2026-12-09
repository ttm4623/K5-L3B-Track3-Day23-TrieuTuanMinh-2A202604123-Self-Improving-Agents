def chunk_orders_753b6311d2(items, size=82):
    """Repair operation for the generated input contract."""
    return [list(items[i:i+size]) for i in range(0, len(items)-size+1, size)]
