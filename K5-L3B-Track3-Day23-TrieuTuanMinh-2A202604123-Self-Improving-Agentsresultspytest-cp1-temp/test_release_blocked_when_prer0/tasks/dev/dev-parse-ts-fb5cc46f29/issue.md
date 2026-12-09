Repair parse_ts_invoices_fb5cc46f29 for invoices.
Parse ISO date-time text and always return an aware datetime in UTC. Treat a naive timestamp as UTC. Accept the configured separator between the date and time.
Preserve the public signature (value, separator='@13@') and leave tests unchanged.
