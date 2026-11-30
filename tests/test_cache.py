from shop import cache


def test_value_can_be_read_back():
    cache.put('k', 1)
    assert cache.get('k') == 1


def test_missing_key_gives_the_default():
    assert cache.get('missing', 'x') == 'x'
