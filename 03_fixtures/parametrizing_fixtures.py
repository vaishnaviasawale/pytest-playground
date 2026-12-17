# https://docs.pytest.org/en/stable/how-to/fixtures.html#parametrizing-fixtures

# we can flag the fixture to create two smtp_connection fixture instances which
# will cause all tests using the fixture to run twice. The fixture function
# gets access to each parameter through the special request object:

import smtplib

import pytest


@pytest.fixture(scope="module", params=["smtp.gmail.com", "mail.python.org"])
def smtp_connection(request):
    smtp_connection = smtplib.SMTP(request.param, 587, timeout=5)
    yield smtp_connection
    print(f"finalizing {smtp_connection}")
    smtp_connection.close()


# The test functions invoking these fixtures will each run twice, against the
# different smtp_connection instances.

# pytest will build a string that is the test ID for each fixture value in a
# parametrized fixture, e.g. test_ehlo[smtp.gmail.com] and
# test_ehlo[mail.python.org] in the above examples. These IDs can be used with
# -k to select specific cases to run, and they will also identify the specific
# case when one is failing. Running pytest with --collect-only will show the
# generated IDs.

# Numbers, strings, booleans and None will have their usual string
# representation used in the test ID. For other objects, pytest will make a
# string based on the argument name. It is possible to customise the string
# used in a test ID for a certain fixture value by using the ids keyword
# argument:


@pytest.fixture(params=[0, 1], ids=["spam", "ham"])
def a(request):
    return request.param


def test_a(a):
    pass


def idfn(fixture_value):
    if fixture_value == 0:
        return "eggs"
    else:
        return None


@pytest.fixture(params=[0, 1], ids=idfn)
def b(request):
    return request.param


def test_b(b):
    pass


# 03_fixtures/parametrizing_fixtures.py::test_a[spam] PASSED
# 03_fixtures/parametrizing_fixtures.py::test_a[ham] PASSED
# 03_fixtures/parametrizing_fixtures.py::test_b[eggs] PASSE
# 03_fixtures/parametrizing_fixtures.py::test_b[1] PASSED

# pytest.param() is a wrapper that lets you attach metadata to individual
# parameter values, most commonly marks that control how pytest handles that
# specific parameter.
# 0 and 1 are plain parameters → test_data runs twice (once with 0, once with
# 1)
# pytest.param(2, marks=pytest.mark.skip) wraps the value 2 with the skip mark
# → test_data[2] is skipped instead of running
# Why use pytest.param() instead of just removing 2?

# You keep the parameter in the fixture definition but tell pytest not to run
# it. This is useful when you want to:

# Temporarily skip a parameter without deleting it
# Document that this parameter exists but is known to be broken/unfinished
# Skip it conditionally based on context (e.g., only on certain platforms)


@pytest.fixture(params=[0, 1, pytest.param(2, marks=pytest.mark.skip)])
def data_set(request):
    return request.param


def test_data(data_set):
    pass


# 03_fixtures/parametrizing_fixtures.py::test_data[2] SKIPPED (unconditional skip)


# @pytest.fixture(params=[
#     0,
#     pytest.param(1, marks=pytest.mark.xfail),  # Expected to fail
#     pytest.param(2, marks=pytest.mark.slow),   # Custom mark
# ])

# You can also apply multiple marks to one parameter:


# pytest.param(2, marks=[pytest.mark.skip, pytest.mark.slow])
