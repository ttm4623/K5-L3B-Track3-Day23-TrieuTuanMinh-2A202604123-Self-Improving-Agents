from decimal import Decimal, ROUND_HALF_UP

def round_money_sensor_readings_ce11f96b5c(value, places=2, *, minor_floor='62.00'):
    """Repair operation for the generated input contract."""
    if value == '': value = minor_floor
    return Decimal(str(round(float(value), places)))
