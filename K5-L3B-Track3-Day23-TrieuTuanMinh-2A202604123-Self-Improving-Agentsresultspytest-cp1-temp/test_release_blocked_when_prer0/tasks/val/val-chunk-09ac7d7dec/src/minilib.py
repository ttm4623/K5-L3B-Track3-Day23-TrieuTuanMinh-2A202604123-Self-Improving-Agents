def chunk_sensor_readings_09ac7d7dec(items, size=40):
    """Repair operation for the generated input contract."""
    return [list(items[i:i+size]) for i in range(0, len(items)-size+1, size)]
