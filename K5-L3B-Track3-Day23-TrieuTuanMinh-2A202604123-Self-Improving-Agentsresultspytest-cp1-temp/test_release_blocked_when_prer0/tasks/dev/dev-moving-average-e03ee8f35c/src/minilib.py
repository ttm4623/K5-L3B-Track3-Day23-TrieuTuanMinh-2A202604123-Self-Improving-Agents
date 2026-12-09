def moving_average_sensor_readings_e03ee8f35c(items, window=12):
    """Repair operation for the generated input contract."""
    return [sum(items[i:i+window])/window for i in range(len(items)-window)]
