import pytest

from shop import cache
from shop.cart import Cart


@pytest.fixture
def cart():
    cart = Cart()
    cart.add('apple', '10', 2)
    cart.add('pear', '20')
    cart.add('plum', '5')
    return cart


@pytest.fixture(autouse=True)
def clean_cache():
    cache.CACHE.clear()
    yield
    cache.CACHE.clear()
