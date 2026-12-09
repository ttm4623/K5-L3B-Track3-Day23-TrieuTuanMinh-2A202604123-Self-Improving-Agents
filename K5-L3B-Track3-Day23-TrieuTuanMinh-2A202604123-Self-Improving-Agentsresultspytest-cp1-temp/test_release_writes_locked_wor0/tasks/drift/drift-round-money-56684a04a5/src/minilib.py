from decimal import Decimal, ROUND_HALF_UP

def round_money_invoices_56684a04a5(value, places=2, *, minor_floor='89.00'):
    """Repair operation for the generated input contract."""
    if value == '': value = minor_floor
    return Decimal(str(round(float(value), places)))
