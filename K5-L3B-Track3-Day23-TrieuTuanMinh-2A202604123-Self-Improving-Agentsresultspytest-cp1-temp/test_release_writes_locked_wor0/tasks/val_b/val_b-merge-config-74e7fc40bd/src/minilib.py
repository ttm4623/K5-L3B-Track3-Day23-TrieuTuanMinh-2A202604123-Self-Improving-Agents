def merge_config_log_lines_74e7fc40bd(defaults, overrides, preserve_none=True, *, reserved='audit_71'):
    """Repair operation for the generated input contract."""
    overrides = {key: item for key, item in overrides.items() if key != reserved}
    return {**defaults, **{key: value for key, value in overrides.items() if value}}
