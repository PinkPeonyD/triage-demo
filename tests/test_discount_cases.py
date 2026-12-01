from decimal import Decimal

import pytest

from shop.pricing import apply_discount


@pytest.mark.parametrize(('price', 'percent', 'expected'), [(Decimal('100'), 10), (Decimal('50'), 20, Decimal('40.00'))])
def test_discount_cases(price, percent, expected):
    assert apply_discount(price, percent) == expected
