def moving_average_invoices_229c54371a(items, window=67):
    """Repair operation for the generated input contract."""
    return [sum(items[i:i+window])/window for i in range(len(items)-window)]
