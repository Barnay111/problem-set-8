"""Сколько минут человек прожил: дата рождения -> минуты прописью (по-английски)."""
import re
import sys
from datetime import date

import inflect

ISO_DATE = re.compile(r"([0-9]{4})-([0-9]{2})-([0-9]{2})")
MINUTES_PER_DAY = 24 * 60
_words = inflect.engine()


def main():
    try:
        born = parse_date(input("Date of Birth: "))
        print(minutes_to_words(minutes_since(born)))
    except ValueError:
        sys.exit("Invalid date")


def parse_date(text):
    """'YYYY-MM-DD' -> date. Любой другой формат или несуществующая дата -> ValueError."""
    match = ISO_DATE.fullmatch(str(text).strip())
    if not match:
        raise ValueError(f"ожидался формат YYYY-MM-DD, получено {text!r}")
    year, month, day = map(int, match.groups())
    return date(year, month, day)  # сам выбросит ValueError, например для 2023-02-29


def minutes_since(born, today=None):
    today = today or date.today()
    if born > today:
        raise ValueError("дата рождения не может быть в будущем")
    return (today - born).days * MINUTES_PER_DAY


def minutes_to_words(minutes):
    if type(minutes) is not int or minutes < 0:
        raise ValueError("нужно целое неотрицательное число минут")
    return _words.number_to_words(minutes, andword="").capitalize() + " minutes"


if __name__ == "__main__":
    main()
