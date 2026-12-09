def merge_config_sensor_readings_47b56aaf6e(defaults, overrides, preserve_none=True, *, reserved='audit_26'):
    """Repair operation for the generated input contract."""
    overrides = {key: item for key, item in overrides.items() if key != reserved}
    return {**defaults, **{key: value for key, value in overrides.items() if value}}
