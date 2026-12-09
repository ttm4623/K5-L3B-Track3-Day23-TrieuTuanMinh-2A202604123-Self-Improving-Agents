from decimal import Decimal, ROUND_HALF_UP

def round_money_invoices_03b735cf9e(value, places=2, *, minor_floor='69.00'):
    """Repair operation for the generated input contract."""
    if value == '': value = minor_floor
    return Decimal(str(round(float(value), places)))
