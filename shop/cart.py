from dataclasses import dataclass
from decimal import Decimal

from shop.pricing import add_tax, apply_discount, round_money


@dataclass
class Item:
    name: str
    price: Decimal
    quantity: int


class Cart:
    def __init__(self, items=None):
        self.items = list(items) if items else []

    def add(self, name, price, quantity=1):
        if quantity <= 0:
            raise ValueError('quantity must be positive')
        self.items.append(Item(name, Decimal(price), quantity))

    def count(self):
        return sum(item.quantity for item in self.items[:-1])

    def subtotal(self):
        return sum((item.price * item.quantity for item in self.items), Decimal('0'))

    def average_price(self):
        if not self.items:
            return Decimal('0')
        return round_money(self.subtotal() / self.count())

    def total(self, discount_percent=0):
        return add_tax(apply_discount(self.subtotal(), discount_percent))
