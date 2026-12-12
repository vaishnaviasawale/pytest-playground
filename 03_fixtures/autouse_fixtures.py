# https://docs.pytest.org/en/stable/how-to/fixtures.html#autouse-fixtures-fixtures-you-don-t-have-to-request

# “Autouse” fixtures are a convenient way to make all tests automatically
# request them.
# This can cut out a lot of redundant requests


import pytest


@pytest.fixture
def first_entry():
    return "a"


@pytest.fixture
def order(first_entry):
    return []


@pytest.fixture(autouse=True)
def append_first(order, first_entry):
    return order.append(first_entry)


def test_string_only(order, first_entry):
    assert order == [first_entry]


def test_string_and_int(order, first_entry):
    order.append(2)
    assert order == [first_entry, 2]


# In this example, the append_first fixture is an autouse fixture. Because it
# happens automatically, both tests are affected by it, even though neither
# test requested it. That doesn’t mean they can’t be requested though; just
# that it isn’t necessary.

#  Including `first_entry` in `order`'s params is **not strictly necessary**
# for the code to work, but it serves a purpose.

# Here's what's happening:

# 1. **Declaring a dependency ensures execution order**: By putting
# `first_entry` as a parameter in `order`, you're explicitly telling pytest
# "set up `first_entry` before you set up `order`". This establishes a clear
# dependency chain.

# 2. **Without it, the code would still work** because:
#    - When the test runs, it requests both `order` and `first_entry`
#    - The autouse `append_first` fixture depends on both, so pytest figures
# out it needs both anyway
#    - Both would be initialized before the test runs

# 3. **Why include it then?**
#    - **Explicit > implicit**: It makes the relationship between fixtures
# obvious to anyone reading the code
#    - **Demonstration**: This is an educational example showing how fixture
# dependencies work
#    - **Safety**: If you later remove `append_first` or change the test, the
# dependency is still declared
