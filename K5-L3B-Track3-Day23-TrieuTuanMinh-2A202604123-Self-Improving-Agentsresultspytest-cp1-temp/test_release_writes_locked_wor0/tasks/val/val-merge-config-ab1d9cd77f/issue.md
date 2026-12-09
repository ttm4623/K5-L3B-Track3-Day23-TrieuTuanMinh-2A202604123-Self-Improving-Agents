Repair merge_config_sensor_readings_ab1d9cd77f for sensor readings.
Merge new values over defaults, preserving explicit None when preserve_none is enabled and retaining untouched defaults. Ignore changes to the configured read-only key.
Preserve the public signature (defaults, overrides, preserve_none=True, *, reserved='audit_58') and leave tests unchanged.
