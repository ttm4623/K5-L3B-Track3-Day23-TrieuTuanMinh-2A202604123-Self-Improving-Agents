def chunk_sensor_readings_0cb759c88b(items, size=32):
    """Repair operation for the generated input contract."""
    return [list(items[i:i+size]) for i in range(0, len(items)-size+1, size)]
