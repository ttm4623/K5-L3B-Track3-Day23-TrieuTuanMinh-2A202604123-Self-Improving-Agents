Repair chunk_sensor_readings_0cb759c88b for sensor readings.
Divide items into batches and keep the final partial batch. Reject empty input and nonpositive size.
Preserve the public signature (items, size=32) and leave tests unchanged.
