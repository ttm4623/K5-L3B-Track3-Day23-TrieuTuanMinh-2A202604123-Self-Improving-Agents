Repair merge_config_sensor_readings_42f448b180 for sensor readings.
Merge new values over defaults, preserving explicit None when preserve_none is enabled and retaining untouched defaults. Ignore changes to the configured read-only key.
Preserve the public signature (defaults, overrides, preserve_none=True, *, reserved='audit_34') and leave tests unchanged.
