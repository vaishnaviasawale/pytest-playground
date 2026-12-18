# https://docs.pytest.org/en/stable/how-to/fixtures.html#automatic-grouping-of-tests-by-fixture-instances


# pytest minimizes the number of active fixtures during test runs. If there is
# parametrized fixture, then all the tests using it will first execute with one
# instance and then finalizers are called before the next fixture instance is
# created. Among other things, this eases testing of applications which create
# and use global state.

# The following example uses two parametrized fixtures, one of which is scoped
# on a per-module basis, and all the functions perform print calls to show the
# setup/teardown flow:

import pytest


@pytest.fixture(scope="module", params=["mod1", "mod2"])
def modarg(request):
    param = request.param
    print(" SETUP modarg", param)
    yield param
    print(" TEARDOWN modarg", param)


@pytest.fixture(scope="function", params=[1, 2])
def otherarg(request):
    param = request.param
    print(" SETUP otherarg", param)
    yield param
    print(" TEARDOWN otherarg", param)


def test_0(otherarg):
    print("  RUN test0 with otherarg", otherarg)


def test_1(modarg):
    print("  RUN test1 with modarg", modarg)


def test_2(otherarg, modarg):
    print(f"  RUN test2 with otherarg {otherarg} and modarg {modarg}")


#  uv run pytest automatic_grouping.py -v -s

# collected 8 items

# automatic_grouping.py::test_0[1]  SETUP otherarg 1
#   RUN test0 with otherarg 1
# PASSED TEARDOWN otherarg 1

# automatic_grouping.py::test_0[2]  SETUP otherarg 2
#   RUN test0 with otherarg 2
# PASSED TEARDOWN otherarg 2

# automatic_grouping.py::test_1[mod1]  SETUP modarg mod1
#   RUN test1 with modarg mod1
# PASSED
# automatic_grouping.py::test_2[mod1-1]  SETUP otherarg 1
#   RUN test2 with otherarg 1 and modarg mod1
# PASSED TEARDOWN otherarg 1

# automatic_grouping.py::test_2[mod1-2]  SETUP otherarg 2
#   RUN test2 with otherarg 2 and modarg mod1
# PASSED TEARDOWN otherarg 2

# automatic_grouping.py::test_1[mod2]  TEARDOWN modarg mod1
#  SETUP modarg mod2
#   RUN test1 with modarg mod2
# PASSED
# automatic_grouping.py::test_2[mod2-1]  SETUP otherarg 1
#   RUN test2 with otherarg 1 and modarg mod2
# PASSED TEARDOWN otherarg 1

# automatic_grouping.py::test_2[mod2-2]  SETUP otherarg 2
#   RUN test2 with otherarg 2 and modarg mod2
# PASSED TEARDOWN otherarg 2
#  TEARDOWN modarg mod2


# You can see that the parametrized module-scoped modarg resource caused an
# ordering of test execution that led to the fewest possible “active”
# resources. The finalizer for the mod1 parametrized resource was executed
# before the mod2 resource was setup.

# In particular notice that test_0 is completely independent and finishes
# first. Then test_1 is executed with mod1, then test_2 with mod1, then test_1
# with mod2 and finally test_2 with mod2.

# The otherarg parametrized resource (having function scope) was set up before
# and torn down after every test that used it.
