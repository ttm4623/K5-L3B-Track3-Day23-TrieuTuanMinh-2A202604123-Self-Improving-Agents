def paginate_invoices_5fb5a41903(items, offset=0, size=31):
    """Repair operation for the generated input contract."""
    return list(items[min(offset, len(items)-1):][:size])
