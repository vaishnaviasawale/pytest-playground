# https://docs.pytest.org/en/stable/how-to/fixtures.html#fixtures-are-reusable

# Different tests can request the same fixtures

# Each test here is being given its own copy of that list object, which means
# the order fixture is getting executed twice (the same is true for the
# first_entry fixture).
import pytest


# Arrange
@pytest.fixture
def first_entry():
    return "a"


# Arrange
@pytest.fixture
def order(first_entry):
    return [first_entry]


def test_string(order):
    # Act
    order.append("b")

    # Assert
    assert order == ["a", "b"]


def test_int(order):
    # Act
    order.append(2)

    # Assert
    assert order == ["a", 2]
