# https://docs.pytest.org/en/stable/how-to/fixtures.html#scope-sharing-fixtures-across-classes-modules-packages-or-session

# Possible values for scope are: function, class, module, package or session.

# Fixture scopes
# Fixtures are created when first requested by a test, and are destroyed based on their scope:

# function: the default scope, the fixture is destroyed at the end of the test.

# class: the fixture is destroyed during teardown of the last test in the class.

# module: the fixture is destroyed during teardown of the last test in the module.

# package: the fixture is destroyed during teardown of the last test in the package where the fixture is defined, including sub-packages and sub-directories within it.

# session: the fixture is destroyed at the end of the test session.

# There can also be dynamic scopes

# Here, creating a connection to the pre-existing SMTP server will be done once
# per test module


# content of conftest.py

import smtplib

import pytest


@pytest.fixture(scope="module")
def smtp_connection():
    return smtplib.SMTP("smtp.gmail.com", 587, timeout=5)


# content of test_module.py


def test_ehlo(smtp_connection):
    response, msg = smtp_connection.ehlo()
    assert response == 250
    assert b"smtp.gmail.com" in msg
    assert 0  # for demo purposes


def test_noop(smtp_connection):
    response, msg = smtp_connection.noop()
    assert response == 250
    assert 0  # for demo purposes


# Here, the test_ehlo needs the smtp_connection fixture value. pytest will
# discover and call the @pytest.fixture marked smtp_connection fixture function.
