def moving_average_invoices_48495aef79(items, window=87):
    """Repair operation for the generated input contract."""
    return [sum(items[i:i+window])/window for i in range(len(items)-window)]
