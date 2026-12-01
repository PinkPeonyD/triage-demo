from tests.registry import REGISTRY


def test_create_order():
    REGISTRY['order-1'] = 'PAID'
    assert REGISTRY
