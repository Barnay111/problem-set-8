import pytest

from jar import Jar


def test_new_jar_is_empty_with_default_capacity():
    jar = Jar()
    assert (jar.capacity, jar.size, str(jar)) == (12, 0, "")


@pytest.mark.parametrize("capacity", [0, 1, 50])
def test_custom_capacity(capacity):
    assert Jar(capacity).capacity == capacity


@pytest.mark.parametrize("bad", [-3, 4.0, "7", None, False])
def test_invalid_capacity_is_rejected(bad):
    with pytest.raises(ValueError):
        Jar(bad)


def test_str_shows_one_cookie_per_item():
    jar = Jar()
    jar.deposit(1)
    assert str(jar) == "🍪"
    jar.deposit(4)
    assert str(jar) == "🍪" * 5


def test_deposit_up_to_the_limit():
    jar = Jar(3)
    jar.deposit(3)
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


@pytest.mark.parametrize("bad", [-2, 0.5, "1"])
def test_withdraw_rejects_bad_amounts(bad):
    jar = Jar()
    jar.deposit(5)
    with pytest.raises(ValueError):
        jar.withdraw(bad)
