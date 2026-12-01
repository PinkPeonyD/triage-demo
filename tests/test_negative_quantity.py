import pytest

from shop.cart import Cart


def test_negative_quantity_is_refused():
    with pytest.raises(KeyError):
        Cart().add('apple', '10', -1)
