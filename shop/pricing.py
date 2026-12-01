from decimal import ROUND_HALF_UP, Decimal

TAX_RATE = Decimal('0.10')
FREE_SHIPPING_FROM = Decimal('100')
SHIPPING_COST = Decimal('5')


def round_money(value):
    return value.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)


def apply_discount(price, percent):
    if not 0 <= percent <= 100:
        raise ValueError('percent must be between 0 and 100')
    return round_money(price * (Decimal(100) - Decimal(percent)) / Decimal(100))


def add_tax(price):
    return round_money(price * (Decimal(1) + TAX_RATE))


def shipping_cost(subtotal):
    if subtotal >= FREE_SHIPPING_FROM:
        return Decimal('0')
    return SHIPPING_COST


# The free shipping limit is FREE_SHIPPING_FROM.
