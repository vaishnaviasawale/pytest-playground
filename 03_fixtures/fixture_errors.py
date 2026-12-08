import pytest


@pytest.fixture
def order():
    return []


@pytest.fixture
def append_first(order):
    order.append(1)


@pytest.fixture
def append_second(order, append_first):
    order.extend([2])


@pytest.fixture(autouse=True)
def append_third(order, append_second):
    order += [3]


def test_order(order):
    assert order == [1, 2, 3]


# The dependency chain

# Each fixture names the ones it needs, so pytest has to run them in this
# order:

# order → append_first → append_second → append_third

# append_second asks for append_first, so append_first must finish first.
# append_third asks for append_second, so it goes last. This is why the list
# comes out as 1, 2, 3 and not in some other order.

# The autouse=True part

# The test only asks for order. It never mentions append_third. Normally that
# fixture would never run.

# autouse=True makes pytest run append_third for every test automatically.
# That pulls in the whole chain, because append_third needs append_second,
# which needs append_first.

# The shared list

# Inside one test, a fixture runs only once, and everyone who asks for it gets
# the same result. So order is one list shared by the test and all three
# append fixtures. Each fixture adds to that same list, and the test sees the
# finished [1, 2, 3].

# Step by step
# Pytest starts test_order.
# It sees the autouse fixture append_third and works out what it needs.
# It creates order ([]).
# It runs append_first, so the list is [1].
# It runs append_second, so the list is [1, 2].
# It runs append_third, so the list is [1, 2, 3].
# It runs the test with that list, and the assert passes.
# The main idea

# Fixtures that depend on each other run in order, and autouse fixtures run
# without being asked. Together these let you set things up in a predictable
# order.

# pytest does its best to put all the fixtures for a given test in a linear
# order so that it can see which fixture happens first, second, third, and so
# on. If an earlier fixture has a problem, though, and raises an exception,
# pytest will stop executing fixtures for that test and mark the test as
# having an error.

# When a test is marked as having an error, it doesn’t mean the test failed,
# though. It just means the test couldn’t even be attempted because one of the
# things it depends on had a problem.

# This is one reason why it’s a good idea to cut out as many unnecessary
# dependencies as possible for a given test. That way a problem in something
# unrelated isn’t causing us to have an incomplete picture of what may or may
# not have issues.
