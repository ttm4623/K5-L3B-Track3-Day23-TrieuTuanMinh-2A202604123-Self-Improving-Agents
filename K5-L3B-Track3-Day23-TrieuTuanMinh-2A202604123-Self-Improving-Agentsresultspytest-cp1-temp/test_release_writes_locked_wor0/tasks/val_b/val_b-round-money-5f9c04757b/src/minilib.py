from decimal import Decimal, ROUND_HALF_UP

def round_money_invoices_5f9c04757b(value, places=2, *, minor_floor='77.00'):
    """Repair operation for the generated input contract."""
    if value == '': value = minor_floor
    return Decimal(str(round(float(value), places)))
