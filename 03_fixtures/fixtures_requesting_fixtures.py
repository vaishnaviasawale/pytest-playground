# https://docs.pytest.org/en/stable/how-to/fixtures.html#fixtures-can-request-other-fixtures

import pytest


# Arrange
@pytest.fixture
def first_entry():
    return "a"


# Arrange
@pytest.fixture
def order(first_entry):
    return [first_entry, "b"]


def test_string(order):
    # Act
    order.append("c")
    # When you use order as a parameter in your test function, pytest injects
    # the fixture's return value, not the function itself.
    # rder in test_string(order) is already the list ["a", "b"] — not the
    # function

    # This does not work
    # ls = order()
    # ls.append("c")
    # trying to call a list as if it were a function, which raises TypeError:
    # 'list' object is not callable

    # Assert
    assert order == ["a", "b", "c"]


# Can also be written as:
# def first_entry():
#     return "a"


# def order(first_entry):
#     return [first_entry]


# def test_string(order):
#     # Act
#     order.append("b")

#     # Assert
#     assert order == ["a", "b"]


# entry = first_entry()
# the_list = order(first_entry=entry)
# test_string(order=the_list)
