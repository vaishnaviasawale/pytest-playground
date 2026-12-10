# https://docs.pytest.org/en/stable/how-to/fixtures.html#fixture-parametrize

import pytest


class Fruit:
    def __init__(self, name):
        self.name = name
        self.cubed = False

    def cube(self):
        self.cubed = True


class FruitSalad:
    def __init__(self, *fruit_bowl):
        self.fruit = fruit_bowl
        self._cube_fruit()

    def _cube_fruit(self):
        for fruit in self.fruit:
            fruit.cube()


# Arrange
@pytest.fixture
def fruit_bowl():
    return [Fruit("apple"), Fruit("banana")]


def test_fruit_salad(fruit_bowl):
    # Act
    fruit_salad = FruitSalad(*fruit_bowl)

    # Assert
    assert all(fruit.cubed for fruit in fruit_salad)


# “Requesting” fixtures
# At a basic level, test functions request fixtures they require by declaring
# them as arguments.

# When pytest goes to run a test, it looks at the parameters in that test
# function’s signature, and then searches for fixtures that have the same
# names as those parameters. Once pytest finds them, it runs those fixtures,
# captures what they returned (if anything), and passes those objects into
# the test function as arguments.

# In this example, test_fruit_salad “requests” fruit_bowl (i.e. def
# test_fruit_salad(fruit_bowl):), and when pytest sees this, it will execute
# the fruit_bowl fixture function and pass the object it returns into
# test_fruit_salad as the fruit_bowl argument.

# Here’s roughly what’s happening if we were to do it by hand:

# def fruit_bowl():
#     return [Fruit("apple"), Fruit("banana")]


# def test_fruit_salad(fruit_bowl):
#     # Act
#     fruit_salad = FruitSalad(*fruit_bowl)

#     # Assert
#     assert all(fruit.cubed for fruit in fruit_salad.fruit)


# # Arrange
# bowl = fruit_bowl()
# test_fruit_salad(fruit_bowl=bowl)
