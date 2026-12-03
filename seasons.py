import re
import sys
from datetime import date
from typing import Protocol

import inflect

MINUTES_PER_DAY = 24 * 60


class Clock(Protocol):
    def today(self) -> date: ...


class NumberSpeller(Protocol):
    def spell(self, number: int) -> str: ...


class SystemClock:
    def today(self) -> date:
        return date.today()


class FixedClock:
    def __init__(self, day: date) -> None:
        self._day = day

    def today(self) -> date:
        return self._day


class InflectSpeller:
    def __init__(self) -> None:
        self._engine = inflect.engine()

    def spell(self, number: int) -> str:
        return self._engine.number_to_words(number, andword="")


class DateParser:
    PATTERN = re.compile(r"([0-9]{4})-([0-9]{2})-([0-9]{2})")

    def parse(self, text: str) -> date:
        match = self.PATTERN.fullmatch(str(text).strip())
        if not match:
            raise ValueError(f"ожидался формат YYYY-MM-DD, получено {text!r}")
        year, month, day = map(int, match.groups())
        return date(year, month, day)


class MinutesCalculator:
    def __init__(self, clock: Clock) -> None:
        self._clock = clock

    def minutes_since(self, born: date) -> int:
        today = self._clock.today()
        if born > today:
            raise ValueError("дата рождения не может быть в будущем")
        return (today - born).days * MINUTES_PER_DAY


class MinutesFormatter:
    def __init__(self, speller: NumberSpeller) -> None:
        self._speller = speller

    def format(self, minutes: int) -> str:
        if type(minutes) is not int or minutes < 0:
            raise ValueError("нужно целое неотрицательное число минут")
        return self._speller.spell(minutes).capitalize() + " minutes"


def main():
    parser = DateParser()
    calculator = MinutesCalculator(SystemClock())
    formatter = MinutesFormatter(InflectSpeller())
    try:
        born = parser.parse(input("Date of Birth: "))
        print(formatter.format(calculator.minutes_since(born)))
    except ValueError:
        sys.exit("Invalid date")


if __name__ == "__main__":
    main()
