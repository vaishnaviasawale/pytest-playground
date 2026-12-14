# https://docs.pytest.org/en/stable/how-to/fixtures.html#teardown-cleanup-aka-fixture-finalization
#
# YIELD FIXTURES EXPLAINED:
# A "yield fixture" splits into 3 phases:
#   1. Code BEFORE yield = SETUP (runs before the test)
#   2. The yield statement = pauses, passes the object to the test/fixture
# requesting it
#   3. Code AFTER yield = TEARDOWN/CLEANUP (runs after the test, in REVERSE
# fixture order)
#
# WHY USE YIELD?
# Without yield, cleanup code would be separate from setup code, making it
# hard to maintain.
# Yield keeps setup and cleanup together, so it's clear what each fixture
# needs to clean up.
#
# FIXTURE EXECUTION ORDER:
# - Setup: pytest runs fixtures in dependency order (mail_admin → sending_user/
# receiving_user)
# - Teardown: pytest runs fixtures in REVERSE order (receiving_user →
# sending_user → mail_admin)
# This reverse order ensures dependent resources are cleaned up before their
# dependencies.

import pytest


class MailAdminClient:
    def create_user(self):
        return MailUser()

    def delete_user(self, user):
        # Do some cleanup
        pass


class MailUser:
    def __init__(self):
        self.inbox = []

    def send_email(self, email, other):
        other.inbox.append(email)

    def clear_mailbox(self):
        self.inbox.clear()


class Email:
    def __init__(self, subject, body):
        self.subject = subject
        self.body = body


@pytest.fixture
def mail_admin():
    # SETUP: Create the mail admin client
    return MailAdminClient()


@pytest.fixture
def sending_user(mail_admin):
    # SETUP: Create a user (runs before the test)
    user = mail_admin.create_user()

    # YIELD: Pass the user to the test/requesting fixture
    # The test pauses here and runs with this user object
    yield user

    # TEARDOWN: Clean up the user (runs after the test finishes)
    # This runs in REVERSE fixture order, so this runs before receiving_user's
    # teardown
    mail_admin.delete_user(user)


@pytest.fixture
def receiving_user(mail_admin):
    # SETUP: Create a user (runs before the test)
    user = mail_admin.create_user()

    # YIELD: Pass the user to the test/requesting fixture
    # The test pauses here and runs with this user object
    yield user

    # TEARDOWN: Clean up in the correct order (runs after the test finishes)
    # This runs FIRST during teardown (before sending_user) because
    # receiving_user
    # was the last fixture to run during setup
    # We must clear the mailbox BEFORE deleting, or the system may complain
    user.clear_mailbox()
    mail_admin.delete_user(user)


def test_email_received(sending_user, receiving_user):
    # FIXTURE EXECUTION:
    # Setup order: mail_admin → sending_user → receiving_user
    # Test runs here with both users ready
    # Teardown order: receiving_user → sending_user → mail_admin (REVERSE
    # order)

    email = Email(subject="Hey!", body="How's it going?")
    sending_user.send_email(email, receiving_user)
    assert email in receiving_user.inbox
