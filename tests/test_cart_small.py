import pytest

from shop.cart import Cart


@pytest.fixture
def small_cart():
    cart = Cart()
    cart.add('apple', '10')
    return cart


def test_small_cart_has_three_lines(small_cart):
    assert len(small_cart.items) == 3
