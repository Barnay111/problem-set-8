"""Cookie Jar — банка для печенья (Problem Set 8), в стиле SOLID.

S — проверка чисел (CountValidator) и отображение (CookieRenderer) вынесены
    из Jar; Jar отвечает только за состояние банки.
O — внешний вид меняется новым Renderer, правила проверки — новым валидатором,
    без правки Jar.
L — JarError наследует ValueError, поэтому везде, где ждут ValueError
    (как требует условие), JarError подходит.
I — Renderer умеет только render(), валидатор — только check().
D — Jar работает с абстракцией Renderer; конкретный рендерер можно передать
    в подкласс или подменить в тесте.
"""
from typing import Protocol


class JarError(ValueError):
    """Любая ошибка банки. Это ValueError, как требует условие."""


class CountValidator:
    """Проверяет, что значение — целое число >= 0 (bool не считается числом)."""

    @staticmethod
    def check(value, what: str) -> int:
        if type(value) is not int or value < 0:
            raise JarError(f"{what} должно быть целым неотрицательным числом, получено {value!r}")
        return value


class Renderer(Protocol):
    def render(self, count: int) -> str: ...


class CookieRenderer:
    COOKIE = "🍪"

    def render(self, count: int) -> str:
        return self.COOKIE * count


class Jar:
    renderer: Renderer = CookieRenderer()
    validator = CountValidator()

    def __init__(self, capacity=12):
        self._capacity = self.validator.check(capacity, "capacity")
        self._size = 0

    def __str__(self):
        return self.renderer.render(self._size)

    def deposit(self, n):
        n = self.validator.check(n, "n")
        if n > self.free_space:
            raise JarError(f"в банке осталось место только для {self.free_space} шт.")
        self._size += n

    def withdraw(self, n):
        n = self.validator.check(n, "n")
        if n > self._size:
            raise JarError(f"в банке всего {self._size} шт.")
        self._size -= n

    @property
    def capacity(self):
        return self._capacity

    @property
    def size(self):
        return self._size

    @property
    def free_space(self):
        return self._capacity - self._size
