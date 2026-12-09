Repair merge_config_orders_60333fc233 for orders.
Merge new values over defaults, preserving explicit None when preserve_none is enabled and retaining untouched defaults. Ignore changes to the configured read-only key.
Preserve the public signature (defaults, overrides, preserve_none=True, *, reserved='audit_16') and leave tests unchanged.
