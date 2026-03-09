def add(a, b):
    return a + b


def is_leap_year(year):
    if year % 400 == 0:
        return True
    if year % 100 == 0:
        return False
    if year % 4 == 0:
        return True
    return False


def days_in_month(year, month):
    if month < 1 or month > 12:
        raise ValueError(f'Invalid month: {month}')

    days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

    if month == 2 and is_leap_year(year):
        return 29

    return days[month - 1]
