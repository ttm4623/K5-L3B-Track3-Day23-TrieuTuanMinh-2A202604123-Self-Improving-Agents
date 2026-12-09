def moving_average_log_lines_653ea5ae1b(items, window=29):
    """Repair operation for the generated input contract."""
    return [sum(items[i:i+window])/window for i in range(len(items)-window)]
