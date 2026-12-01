from shop.cart import Cart


def test_add_item_puts_a_line_into_the_cart():
    cart = Cart()
    cart.add_item('apple', '10')
    assert cart.count() == 1
