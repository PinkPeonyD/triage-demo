from shop.auth import token


def test_token_is_available():
    assert token()
