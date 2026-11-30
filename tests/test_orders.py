from unittest import mock

import pytest

from shop.orders import checkout, next_status


@pytest.mark.parametrize(('start', 'end'), [('NEW', 'PAID'), ('PAID', 'SHIPPED'), ('SHIPPED', 'DELIVERED')])
def test_status_moves_forward(start, end):
    assert next_status(start) == end


def test_a_delivered_order_has_no_next_status():
    with pytest.raises(ValueError):
        next_status('DELIVERED')


def test_checkout_sends_a_receipt():
    with mock.patch('shop.notify.send_receipt') as send:
        assert checkout({'email': 'a@example.com', 'status': 'NEW'}) == 'PAID'
    send.assert_called_once_with('a@example.com')
