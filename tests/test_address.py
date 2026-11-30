from shop.address import normalize_address


def test_address_is_trimmed():
    assert normalize_address('  Main St 1  ') == 'Main St 1'


def test_missing_address_becomes_empty():
    assert normalize_address(None) == ''
