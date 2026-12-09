def paginate_orders_0151327ca7(items, offset=0, size=6):
    """Repair operation for the generated input contract."""
    return list(items[min(offset, len(items)-1):][:size])
