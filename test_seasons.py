from datetime import date

import pytest

from seasons import minutes_since, minutes_to_words, parse_date


@pytest.mark.parametrize(
    "text, expected",
    [("2001-07-15", date(2001, 7, 15)), (" 2024-02-29 ", date(2024, 2, 29))],
)
def test_parse_valid_dates(text, expected):
    assert parse_date(text) == expected


@pytest.mark.parametrize(
    "text",
    ["15.07.2001", "2001/07/15", "01-07-15", "2001-7-15", "2023-02-29", "2001-00-10", "", "today"],
)
def test_parse_invalid_dates(text):
    with pytest.raises(ValueError):
        parse_date(text)


@pytest.mark.parametrize(
    "born, today, minutes",
    [
        (date(2024, 3, 1), date(2024, 3, 1), 0),
        (date(2024, 3, 1), date(2024, 3, 3), 2880),
        (date(2023, 1, 1), date(2024, 1, 1), 525600),
        (date(2024, 1, 1), date(2025, 1, 1), 527040),  # високосный год
    ],
)
def test_minutes_since(born, today, minutes):
    assert minutes_since(born, today) == minutes


def test_birthday_in_future_is_rejected():
    with pytest.raises(ValueError):
        minutes_since(date(2100, 1, 1), date(2025, 1, 1))


@pytest.mark.parametrize(
    "minutes, words",
    [
        (0, "Zero minutes"),
        (2880, "Two thousand, eight hundred eighty minutes"),
        (525600, "Five hundred twenty-five thousand, six hundred minutes"),
        (1051200, "One million, fifty-one thousand, two hundred minutes"),
    ],
)
def test_minutes_to_words(minutes, words):
    assert minutes_to_words(minutes) == words


@pytest.mark.parametrize("bad", [-1, 2.5, "60"])
def test_minutes_to_words_rejects_bad_input(bad):
    with pytest.raises(ValueError):
        minutes_to_words(bad)
