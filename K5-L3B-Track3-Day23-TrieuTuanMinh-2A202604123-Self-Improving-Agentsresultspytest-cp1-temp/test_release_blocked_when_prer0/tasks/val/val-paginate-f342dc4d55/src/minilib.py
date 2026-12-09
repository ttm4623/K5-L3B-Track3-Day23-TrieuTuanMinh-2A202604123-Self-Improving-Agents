def paginate_invoices_f342dc4d55(items, offset=0, size=39):
    """Repair operation for the generated input contract."""
    return list(items[min(offset, len(items)-1):][:size])
