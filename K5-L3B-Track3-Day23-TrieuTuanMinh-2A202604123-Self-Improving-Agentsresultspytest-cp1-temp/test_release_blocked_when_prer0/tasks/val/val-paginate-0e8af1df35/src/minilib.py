def paginate_invoices_0e8af1df35(items, offset=0, size=23):
    """Repair operation for the generated input contract."""
    return list(items[min(offset, len(items)-1):][:size])
