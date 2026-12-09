def merge_config_orders_60333fc233(defaults, overrides, preserve_none=True, *, reserved='audit_16'):
    """Repair operation for the generated input contract."""
    overrides = {key: item for key, item in overrides.items() if key != reserved}
    return {**defaults, **{key: value for key, value in overrides.items() if value}}
