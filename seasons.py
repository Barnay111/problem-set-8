"""Seasons of Love — сколько минут прожито (Problem Set 8), в стиле SOLID.

S — разбор даты (DateParser), подсчёт минут (MinutesCalculator) и запись
    числа словами (MinutesFormatter) — отдельные классы.
O — другой формат даты или другой язык вывода = новый класс, остальное не меняется.
L — любые часы (SystemClock, FixedClock) и любые «словари» взаимозаменяемы.
I — Clock умеет только today(), NumberSpeller — только spell().
D — калькулятор зависит от абстракции Clock, форматтер — от NumberSpeller;
    конкретные реализации собираются в main().
"""
import re
import sys
from datetime import date
from typing import Protocol

import inflect

MINUTES_PER_DAY = 24 * 60


# ---------- абстракции ----------

class Clock(Protocol):
    def today(self) -> date: ...


class NumberSpeller(Protocol):
    def spell(self, number: int) -> str: ...


# ---------- реализации ----------

class SystemClock:
    def today(self) -> date:
        return date.today()


class FixedClock:
    """Часы с заданной датой — для тестов и воспроизводимых расчётов."""

    def __init__(self, day: date) -> None:
        self._day = day

    def today(self) -> date:
        return self._day


class InflectSpeller:
    """Число английскими словами, без "and" (как в песне из «Rent»)."""

    def __init__(self) -> None:
        self._engine = inflect.engine()

    def spell(self, number: int) -> str:
        return self._engine.number_to_words(number, andword="")


class DateParser:
    """Строка 'YYYY-MM-DD' -> date. Любой другой ввод -> ValueError."""

    PATTERN = re.compile(r"([0-9]{4})-([0-9]{2})-([0-9]{2})")

    def parse(self, text: str) -> date:
        match = self.PATTERN.fullmatch(str(text).strip())
        if not match:
            raise ValueError(f"ожидался формат YYYY-MM-DD, получено {text!r}")
        year, month, day = map(int, match.groups())
        return date(year, month, day)  # сам выбросит ValueError для 2023-02-29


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


# ---------- точка сборки ----------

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
