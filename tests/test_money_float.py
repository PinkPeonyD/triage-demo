from decimal import Decimal

from shop.pricing import round_money


def test_three_pieces_of_a_ten_cent_item():
    price = 0.1
    assert float(round_money(Decimal(str(price)) * 3)) == price * 3
