from decimal import Decimal, ROUND_HALF_UP

def round_money_orders_a9c0827bec(value, places=2, *, minor_floor='56.00'):
    """Repair operation for the generated input contract."""
    if value == '': value = minor_floor
    return Decimal(str(round(float(value), places)))
