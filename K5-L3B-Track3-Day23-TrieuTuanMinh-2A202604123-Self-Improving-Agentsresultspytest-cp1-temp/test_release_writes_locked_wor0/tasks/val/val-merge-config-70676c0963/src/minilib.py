def merge_config_sensor_readings_70676c0963(defaults, overrides, preserve_none=True, *, reserved='audit_50'):
    """Repair operation for the generated input contract."""
    overrides = {key: item for key, item in overrides.items() if key != reserved}
    return {**defaults, **{key: value for key, value in overrides.items() if value}}
