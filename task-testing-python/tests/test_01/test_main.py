import pytest
from simple_library_01.math_functions import add, is_leap_year, days_in_month


class TestAdd:
    def test_positive_numbers(self):
        assert add(2, 3) == 5

    def test_negative_numbers(self):
        assert add(-1, -2) == -3

    def test_mixed_numbers(self):
        assert add(-1, 1) == 0

    def test_floats(self):
        assert add(1.5, 2.5) == 4.0

    def test_zero(self):
        assert add(0, 0) == 0


class TestIsLeapYear:
    def test_divisible_by_400(self):
        assert is_leap_year(2000) is True

    def test_divisible_by_100_not_400(self):
        assert is_leap_year(1900) is False

    def test_divisible_by_4_not_100(self):
        assert is_leap_year(2024) is True

    def test_not_divisible_by_4(self):
        assert is_leap_year(2023) is False

    def test_year_1600(self):
        assert is_leap_year(1600) is True

    def test_year_1700(self):
        assert is_leap_year(1700) is False


class TestDaysInMonth:
    def test_january(self):
        assert days_in_month(2023, 1) == 31

    def test_february_regular(self):
        assert days_in_month(2023, 2) == 28

    def test_february_leap(self):
        assert days_in_month(2024, 2) == 29

    def test_march(self):
        assert days_in_month(2023, 3) == 31

    def test_april(self):
        assert days_in_month(2023, 4) == 30

    def test_may(self):
        assert days_in_month(2023, 5) == 31

    def test_june(self):
        assert days_in_month(2023, 6) == 30

    def test_july(self):
        assert days_in_month(2023, 7) == 31

    def test_august(self):
        assert days_in_month(2023, 8) == 31

    def test_september(self):
        assert days_in_month(2023, 9) == 30

    def test_october(self):
        assert days_in_month(2023, 10) == 31

    def test_november(self):
        assert days_in_month(2023, 11) == 30

    def test_december(self):
        assert days_in_month(2023, 12) == 31

    def test_invalid_month_zero(self):
        with pytest.raises(ValueError):
            days_in_month(2023, 0)

    def test_invalid_month_thirteen(self):
        with pytest.raises(ValueError):
            days_in_month(2023, 13)
