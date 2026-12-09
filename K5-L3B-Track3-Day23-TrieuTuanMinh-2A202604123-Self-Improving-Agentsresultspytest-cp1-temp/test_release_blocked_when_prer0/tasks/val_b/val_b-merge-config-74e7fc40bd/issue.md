Repair merge_config_log_lines_74e7fc40bd for log lines.
Merge new values over defaults, preserving explicit None when preserve_none is enabled and retaining untouched defaults. Ignore changes to the configured read-only key.
Preserve the public signature (defaults, overrides, preserve_none=True, *, reserved='audit_71') and leave tests unchanged.
