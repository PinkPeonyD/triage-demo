from shop.settings_loader import load_settings


def test_settings_have_a_currency():
    assert load_settings()['currency'] == 'EUR'
