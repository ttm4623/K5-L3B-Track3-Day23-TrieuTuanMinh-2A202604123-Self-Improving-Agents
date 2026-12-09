Repair chunk_invoices_50ce085b3a for invoices.
Divide items into batches and keep the final partial batch. Reject empty input and nonpositive size.
Preserve the public signature (items, size=11) and leave tests unchanged.
