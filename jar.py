"""Банка для печенья: класс Jar с ограниченной вместимостью."""


def _require_count(value, what: str) -> int:
    """Проверяет, что value — целое число >= 0 (bool не подходит)."""
    if type(value) is not int or value < 0:
        raise ValueError(f"{what} должно быть целым неотрицательным числом, получено {value!r}")
    return value


class Jar:
    COOKIE = "🍪"

    def __init__(self, capacity=12):
        self._capacity = _require_count(capacity, "capacity")
        self._cookies = 0

    def __str__(self):
        return self.COOKIE * self._cookies

    def __repr__(self):
        return f"Jar(capacity={self._capacity}, size={self._cookies})"

    @property
    def capacity(self):
        return self._capacity

    @property
    def size(self):
        return self._cookies

    @property
    def free_space(self):
        return self._capacity - self._cookies

    def deposit(self, n):
        n = _require_count(n, "n")
        if n > self.free_space:
            raise ValueError(f"в банке осталось место только для {self.free_space} шт.")
        self._cookies += n

    def withdraw(self, n):
        n = _require_count(n, "n")
        if n > self._cookies:
            raise ValueError(f"в банке всего {self._cookies} шт.")
        self._cookies -= n
