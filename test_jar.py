import pytest

from jar import Jar, JarError


def test_init():
    jar = Jar()
    assert (jar.capacity, jar.size) == (12, 0)
    assert Jar(3).capacity == 3
    assert Jar(0).capacity == 0


@pytest.mark.parametrize("bad", [-3, 4.0, "7", None, False])
def test_init_rejects_bad_capacity(bad):
    with pytest.raises(ValueError):
        Jar(bad)


def test_str():
    jar = Jar()
    assert str(jar) == ""
    jar.deposit(1)
    assert str(jar) == "🍪"
    jar.deposit(11)
    assert str(jar) == "🍪" * 12


def test_str_uses_injected_renderer():
    class Hashes:
        def render(self, count):
            return "#" * count

    class TextJar(Jar):
        renderer = Hashes()

    jar = TextJar()
    jar.deposit(3)
    assert str(jar) == "###"


def test_deposit():
    jar = Jar(3)
    jar.deposit(2)
    assert jar.size == 2
    jar.deposit(1)
    assert jar.size == 3
    with pytest.raises(ValueError):
        jar.deposit(1)


@pytest.mark.parametrize("bad", [-1, 1.5, "2", True])
def test_deposit_rejects_bad_amounts(bad):
    with pytest.raises(ValueError):
        Jar().deposit(bad)


def test_withdraw():
    jar = Jar(6)
    jar.deposit(6)
    jar.withdraw(2)
    assert jar.size == 4
    jar.withdraw(4)
    assert jar.size == 0
    with pytest.raises(ValueError):
        jar.withdraw(1)


def test_errors_are_value_errors():
    assert issubclass(JarError, ValueError)
    with pytest.raises(JarError):
        Jar(2).withdraw(5)
