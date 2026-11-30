from datetime import date

from shop.dates import days_until, parse_date


def test_parse_date_reads_day_month_year():
    assert parse_date('31.01.2026') == date(2026, 1, 31)


def test_days_until_counts_whole_days():
    assert days_until(date(2026, 12, 5), today=date(2026, 11, 30)) == 5
