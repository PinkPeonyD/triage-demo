from decimal import Decimal

import pytest

from shop.pricing import add_tax, apply_discount, round_money, shipping_cost


def test_round_money_rounds_half_up():
    assert round_money(Decimal('0.125')) == Decimal('0.13')
    assert round_money(Decimal('2.675')) == Decimal('2.68')


def test_discount_of_ten_percent():
    assert apply_discount(Decimal('100'), 10) == Decimal('90.00')


@pytest.mark.parametrize(
    ('price', 'percent', 'expected'),
    [(Decimal('100'), 0, Decimal('100.00')), (Decimal('80'), 25, Decimal('60.00')), (Decimal('9.99'), 50, Decimal('5.00'))],
)
def test_discount_table(price, percent, expected):
    assert apply_discount(price, percent) == expected


def test_discount_over_hundred_is_refused():
    with pytest.raises(ValueError):
        apply_discount(Decimal('10'), 101)


def test_tax_is_ten_percent():
    assert add_tax(Decimal('100')) == Decimal('115.00')


def test_shipping_is_free_from_one_hundred():
    assert shipping_cost(Decimal('100')) == Decimal('0')
    assert shipping_cost(Decimal('99.99')) == Decimal('5')
