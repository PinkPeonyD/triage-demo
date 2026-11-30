from decimal import Decimal

import pytest

from shop.cart import Cart


def test_count_adds_quantities(cart):
    assert cart.count() == 4


def test_subtotal_uses_quantity(cart):
    assert cart.subtotal() == Decimal('45')


def test_total_with_discount_and_tax(cart):
    assert cart.total(discount_percent=10) == Decimal('44.55')


def test_average_price_per_piece(cart):
    assert cart.average_price() == Decimal('11.25')


def test_average_price_of_an_empty_cart_is_zero():
    assert Cart().average_price() == Decimal('0')


def test_negative_quantity_is_refused():
    with pytest.raises(ValueError):
        Cart().add('apple', '10', -1)


def test_two_carts_do_not_share_items():
    first = Cart()
    first.add('apple', '10')
    assert Cart().items == []
