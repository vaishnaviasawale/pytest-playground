# https://docs.pytest.org/en/stable/how-to/fixtures.html#modularity-using-fixtures-from-a-fixture-function

# Fixtures can use other fixtures
# Here we declare an app fixture which receives the previously defined
# smtp_connection fixture and instantiates an App object with it.


import pytest
from parametrizing_fixtures import smtp_connection


class App:
    def __init__(self, smtp_connection):
        self.smtp_connection = smtp_connection


@pytest.fixture(scope="module")
def app(smtp_connection):
    return App(smtp_connection)


def test_smtp_connection_exists(app):
    assert app.smtp_connection


# fixture_modularity.py::test_smtp_connection_exists[smtp.gmail.com]
# fixture_modularity.py::test_smtp_connection_exists[mail.python.org]

# Due to the parametrization of smtp_connection, the test will run twice with two
# different App instances and respective smtp servers. There is no need for the
# app fixture to be aware of the smtp_connection parametrization because pytest
# will fully analyse the fixture dependency graph.

# Note that the app fixture has a scope of module and uses a module-scoped
# smtp_connection fixture. The example would still work if smtp_connection was
# cached on a session scope: it is fine for fixtures to use “broader” scoped
#     fixtures but not the other way round: A session-scoped fixture could not
# use a module-scoped one in a meaningful way.
