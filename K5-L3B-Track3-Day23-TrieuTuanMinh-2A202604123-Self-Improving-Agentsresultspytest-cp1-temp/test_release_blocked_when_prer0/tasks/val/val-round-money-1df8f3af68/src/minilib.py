from decimal import Decimal, ROUND_HALF_UP

def round_money_orders_1df8f3af68(value, places=2, *, minor_floor='24.00'):
    """Repair operation for the generated input contract."""
    if value == '': value = minor_floor
    return Decimal(str(round(float(value), places)))
