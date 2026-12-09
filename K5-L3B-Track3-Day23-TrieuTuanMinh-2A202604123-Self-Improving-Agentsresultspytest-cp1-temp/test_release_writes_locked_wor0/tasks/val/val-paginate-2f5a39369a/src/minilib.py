def paginate_invoices_2f5a39369a(items, offset=0, size=55):
    """Repair operation for the generated input contract."""
    return list(items[min(offset, len(items)-1):][:size])
