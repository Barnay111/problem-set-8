import pytest
from jar import Jar


def test_init():
    default_jar = Jar()
    assert default_jar.capacity == 12
    assert default_jar.size == 0

    custom_jar = Jar(5)
    assert custom_jar.capacity == 5
    assert custom_jar.size == 0

    for invalid in [-1, 2.5, "10", True]:
        with pytest.raises(ValueError):
            Jar(invalid)


def test_str():
    jar = Jar()
    assert str(jar) == ""
    jar.deposit(2)
    assert str(jar) == "🍪🍪"
    jar.deposit(3)
    assert str(jar) == "🍪🍪🍪🍪🍪"


def test_deposit():
    jar = Jar(4)
    jar.deposit(3)
    assert jar.size == 3
    with pytest.raises(ValueError):
        jar.deposit(2)
    with pytest.raises(ValueError):
        jar.deposit(-1)


def test_withdraw():
    jar = Jar(10)
    jar.deposit(7)
    jar.withdraw(4)
    assert jar.size == 3
    with pytest.raises(ValueError):
        jar.withdraw(5)
    with pytest.raises(ValueError):
        jar.withdraw(-2)
