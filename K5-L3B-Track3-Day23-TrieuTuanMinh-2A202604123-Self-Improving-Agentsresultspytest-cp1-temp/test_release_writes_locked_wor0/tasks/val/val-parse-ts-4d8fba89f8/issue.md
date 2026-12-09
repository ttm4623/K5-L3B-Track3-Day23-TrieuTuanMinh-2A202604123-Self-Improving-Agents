Repair parse_ts_log_lines_4d8fba89f8 for log lines.
Parse ISO date-time text and always return an aware datetime in UTC. Treat a naive timestamp as UTC. Accept the configured separator between the date and time.
Preserve the public signature (value, separator='@47@') and leave tests unchanged.
