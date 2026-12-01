from shop.label import label


def test_new_orders_have_a_label():
    assert label('new') == 'New'
