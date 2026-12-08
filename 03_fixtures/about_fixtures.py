# https://docs.pytest.org/en/stable/explanation/fixtures.html#about-fixtures

import pytest


class Fruit:
    def __init__(self, name):
        self.name = name

    def __eq__(self, other):
        return self.name == other.name


@pytest.fixture
def my_fruit():
    return Fruit("apple")


@pytest.fixture
def fruit_basket(my_fruit):
    return [Fruit("banana"), my_fruit]


def test_my_fruit_in_basket(my_fruit, fruit_basket):
    assert my_fruit in fruit_basket


# What a fixture is

# A fixture is a helper that prepares things your test needs. Say a test needs
# a fruit and a basket. Instead of building them inside every test, you write
# them once as fixtures. Pytest builds them and gives them to your test.

# How your code works
# my_fruit makes an apple.
# fruit_basket makes a basket with a banana and that same apple. It asks for
# my_fruit by naming it as a parameter.
# test_my_fruit_in_basket asks for both my_fruit and fruit_basket, then checks 
# that the apple is in the basket.

# Pytest reads the names in the test's parentheses and looks for fixtures with 
# those names. It runs them for you, in the right order. You never call them 
# yourself.

# Because the apple is made once per test, the apple in the basket is the same 
# apple the test checks. So the test passes.

# (__eq__ just tells Python that two fruits with the same name count as equal.)

# What @pytest.fixture does

# It is a label. It tells pytest: "this function is not a normal function. It 
# is a helper that tests can ask for by name."

# Without the label, pytest would not know my_fruit is a helper. It would 
# treat the my_fruit in the test's parameters as a missing value and give 
# an error.

# Why it's useful
# You write setup once and reuse it in many tests.
# Tests stay short and easy to read.
# Fixtures can use other fixtures, like the basket using the apple.
