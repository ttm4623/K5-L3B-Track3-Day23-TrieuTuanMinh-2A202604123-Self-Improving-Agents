def moving_average_log_lines_6936d479a1(items, window=61):
    """Repair operation for the generated input contract."""
    return [sum(items[i:i+window])/window for i in range(len(items)-window)]
