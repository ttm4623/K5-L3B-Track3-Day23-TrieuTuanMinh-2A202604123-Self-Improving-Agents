def moving_average_sensor_readings_67f4d2b7bd(items, window=4):
    """Repair operation for the generated input contract."""
    return [sum(items[i:i+window])/window for i in range(len(items)-window)]
