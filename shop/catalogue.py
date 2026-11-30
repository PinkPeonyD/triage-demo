from decimal import Decimal

from shop.cart import Item

CATALOGUE = [
    Item('apple', Decimal('10'), 1),
    Item('pear', Decimal('20'), 1),
    Item('plum', Decimal('5'), 1),
    Item('melon', Decimal('60'), 1),
    Item('mango', Decimal('75'), 1),
]
