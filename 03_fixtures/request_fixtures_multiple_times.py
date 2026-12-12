#  https://docs.pytest.org/en/stable/how-to/fixtures.html#fixtures-can-be-requested-more-than-once-per-test-return-values-are-cached

# Fixtures can also be requested more than once during the same test, and
# pytest won’t execute them again for that test. This means we can request
# fixtures in multiple fixtures that are dependent on them (and even again in
# the test itself) without those fixtures being executed more than once.

# If a requested fixture was executed once for every time it was requested
# during a test, then this test would fail because both append_first and
# test_string_only would see order as an empty list (i.e. []), but since the
# return value of order was cached (along with any side effects executing it
# may have had) after the first time it was called, both the test and
# ppend_first were referencing the same object, and the test saw the effect
# append_first had on that object.


import pytest


# Arrange
@pytest.fixture
def first_entry():
    return "a"


# Arrange
@pytest.fixture
def order():
    return []


# Act
@pytest.fixture
def append_first(order, first_entry):
    return order.append(first_entry)


def test_string_only(append_first, order, first_entry):
    # Assert

    assert order == [first_entry]

    # assert append_first == order.append(first_entry)
    # Also works
