from datetime import date


def parse_date(text):
    month, day, year = (int(part) for part in text.split('.'))
    return date(year, month, day)


def days_until(target, today=None):
    return (target - (today or date.today())).days
