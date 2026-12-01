from tests.registry import REGISTRY


def test_report_shows_the_paid_order():
    assert REGISTRY['order-1'] == 'PAID'
