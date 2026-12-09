def moving_average_log_lines_5a4990d9b5(items, window=37):
    """Repair operation for the generated input contract."""
    return [sum(items[i:i+window])/window for i in range(len(items)-window)]
