Repair chunk_invoices_f227677edf for invoices.
Divide items into batches and keep the final partial batch. Reject empty input and nonpositive size.
Preserve the public signature (items, size=3) and leave tests unchanged.
