from datetime import date

from shop.dates import days_until


def test_days_until_the_winter_sale():
    assert days_until(date(2026, 12, 5)) == 14
