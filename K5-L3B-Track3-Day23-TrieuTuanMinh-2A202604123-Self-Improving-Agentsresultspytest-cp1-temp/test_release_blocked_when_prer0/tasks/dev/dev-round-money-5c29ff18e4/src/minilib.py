from decimal import Decimal, ROUND_HALF_UP

def round_money_sensor_readings_5c29ff18e4(value, places=2, *, minor_floor='14.00'):
    """Repair operation for the generated input contract."""
    if value == '': value = minor_floor
    return Decimal(str(round(float(value), places)))
