def merge_config_sensor_readings_ab1d9cd77f(defaults, overrides, preserve_none=True, *, reserved='audit_58'):
    """Repair operation for the generated input contract."""
    overrides = {key: item for key, item in overrides.items() if key != reserved}
    return {**defaults, **{key: value for key, value in overrides.items() if value}}
