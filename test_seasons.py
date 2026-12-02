from datetime import date
import pytest
from seasons import parse_birth_date, get_minutes_lived, format_minutes_in_words


def test_parse_birth_date():
    assert parse_birth_date("1999-01-01") == date(1999, 1, 1)
    assert parse_birth_date("2005-12-31") == date(2005, 12, 31)

    for bad_date in ["January 1, 1999", "1999/01/01", "99-01-01", "2023-02-29", "2023-13-01", ""]:
        with pytest.raises(ValueError):
            parse_birth_date(bad_date)


def test_get_minutes_lived():
    assert get_minutes_lived(date(2020, 1, 1), date(2020, 1, 2)) == 1440
    assert get_minutes_lived(date(2020, 1, 1), date(2021, 1, 1)) == 527040

    with pytest.raises(ValueError):
        get_minutes_lived(date(2030, 1, 1), date(2026, 1, 1))


def test_format_minutes_in_words():
    assert format_minutes_in_words(525600) == "Five hundred twenty-five thousand, six hundred minutes"
    assert format_minutes_in_words(1440) == "One thousand, four hundred forty minutes"

    with pytest.raises(ValueError):
        format_minutes_in_words(-10)
