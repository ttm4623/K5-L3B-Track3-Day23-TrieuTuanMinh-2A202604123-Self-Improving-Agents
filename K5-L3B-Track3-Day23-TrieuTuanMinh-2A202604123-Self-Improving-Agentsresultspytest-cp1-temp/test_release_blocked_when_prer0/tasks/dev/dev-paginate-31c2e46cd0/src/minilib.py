def paginate_orders_31c2e46cd0(items, offset=0, size=14):
    """Repair operation for the generated input contract."""
    return list(items[min(offset, len(items)-1):][:size])
