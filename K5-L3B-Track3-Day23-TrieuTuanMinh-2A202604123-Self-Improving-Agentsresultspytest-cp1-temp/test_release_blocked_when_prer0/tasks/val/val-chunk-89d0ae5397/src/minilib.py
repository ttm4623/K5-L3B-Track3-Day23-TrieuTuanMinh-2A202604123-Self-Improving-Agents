def chunk_sensor_readings_89d0ae5397(items, size=24):
    """Repair operation for the generated input contract."""
    return [list(items[i:i+size]) for i in range(0, len(items)-size+1, size)]
