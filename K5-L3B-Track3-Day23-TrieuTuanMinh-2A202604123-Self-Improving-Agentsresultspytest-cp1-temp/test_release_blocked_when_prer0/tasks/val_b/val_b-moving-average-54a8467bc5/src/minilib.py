def moving_average_invoices_54a8467bc5(items, window=83):
    """Repair operation for the generated input contract."""
    return [sum(items[i:i+window])/window for i in range(len(items)-window)]
