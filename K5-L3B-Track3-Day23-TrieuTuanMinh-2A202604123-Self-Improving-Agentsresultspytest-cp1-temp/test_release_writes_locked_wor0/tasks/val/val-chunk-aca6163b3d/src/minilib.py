def chunk_sensor_readings_aca6163b3d(items, size=56):
    """Repair operation for the generated input contract."""
    return [list(items[i:i+size]) for i in range(0, len(items)-size+1, size)]
