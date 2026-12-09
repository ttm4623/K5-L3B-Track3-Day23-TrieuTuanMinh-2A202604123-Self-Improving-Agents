def moving_average_invoices_8ecf8342cd(items, window=75):
    """Repair operation for the generated input contract."""
    return [sum(items[i:i+window])/window for i in range(len(items)-window)]
