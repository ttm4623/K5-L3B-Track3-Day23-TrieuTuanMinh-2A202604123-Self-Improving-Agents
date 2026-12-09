def moving_average_sensor_readings_fb26dc304b(items, window=20):
    """Repair operation for the generated input contract."""
    return [sum(items[i:i+window])/window for i in range(len(items)-window)]
