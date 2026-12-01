from unittest import mock

from shop.orders import checkout


def test_checkout_sends_the_receipt_once():
    with mock.patch('shop.orders.send_receipt') as send:
        checkout({'email': 'a@example.com', 'status': 'NEW'})
    send.assert_called_once()
