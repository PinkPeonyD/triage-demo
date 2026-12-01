import random
from decimal import Decimal

from shop.catalogue import CATALOGUE


def test_a_random_item_is_cheap():
    item = random.choice(CATALOGUE)
    assert item.price <= Decimal('10')
