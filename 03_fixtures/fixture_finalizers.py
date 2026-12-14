# https://docs.pytest.org/en/stable/how-to/fixtures.html#adding-finalizers-directly
#
# FINALIZERS VS YIELD:
# This file shows an ALTERNATIVE way to do cleanup using request.addfinalizer()
# instead of yield. Both approaches work, but they differ in flexibility.
#
# YIELD APPROACH (from fixture_cleanup.py):
#   - Setup code → yield object → teardown code (all in one place)
#   - Pro: Clear and simple, setup/teardown together
#   - Con: Limited flexibility for complex cleanup scenarios
#
# FINALIZER APPROACH (this file):
#   - Setup code → return object → register cleanup function with addfinalizer()
#   - Pro: More flexible, can register multiple cleanup functions, fine-grained control
#   - Con: Setup and teardown are separate, slightly harder to read
#   - Use when: You need to register multiple cleanup steps or have conditional cleanup
#
# EXECUTION ORDER:
# Finalizers execute in LIFO order (Last In, First Out):
# If you register finalizers A, B, C in that order, they run as: C → B → A

import pytest
from fixture_cleanup import Email, MailAdminClient


@pytest.fixture
def mail_admin():
    # Simple fixture with no cleanup needed
    return MailAdminClient()


@pytest.fixture
def sending_user(mail_admin):
    # This fixture uses the YIELD approach (traditional method)
    # Setup: Create the user
    user = mail_admin.create_user()

    # Yield the user to the test
    yield user

    # Teardown: Delete the user (runs after test completes)
    mail_admin.delete_user(user)


@pytest.fixture
def receiving_user(mail_admin, request):
    # This fixture uses the FINALIZER approach (alternative method)
    # Note: It takes 'request' as a parameter - this is pytest's built-in fixture
    # that gives you access to the test context and allows cleanup registration

    # Setup: Create the user
    user = mail_admin.create_user()

    # Define a cleanup function (this will be called after the test)
    def delete_user():
        mail_admin.delete_user(user)

    # Register the cleanup function with pytest using addfinalizer()
    # This says: "After the test, please call the delete_user() function"
    # Finalizers are executed in LIFO order (last registered runs first)
    request.addfinalizer(delete_user)

    # Return the user to the test/requesting fixture
    # Note: We use 'return' here, NOT 'yield' (that's the key difference!)
    return user


@pytest.fixture
def email(sending_user, receiving_user, request):
    # This fixture also uses the FINALIZER approach
    # It demonstrates that you can have multiple fixtures using finalizers

    # Setup: Create an email and send it
    _email = Email(subject="Hey!", body="How's it going?")
    sending_user.send_email(_email, receiving_user)

    # Define a cleanup function for the mailbox
    def empty_mailbox():
        receiving_user.clear_mailbox()

    # Register this cleanup function
    # This is a DIFFERENT cleanup from receiving_user's cleanup
    # Both finalizers will run, but in LIFO order:
    #   1. empty_mailbox() runs first (registered last)
    #   2. delete_user() from receiving_user runs second (registered earlier)
    request.addfinalizer(empty_mailbox)

    # Return the email to the test
    return _email


def test_email_received(receiving_user, email):
    # Test setup order:
    #   1. mail_admin is created
    #   2. sending_user is created (depends on mail_admin)
    #   3. receiving_user is created and finalizer registered (depends on mail_admin)
    #   4. email is created and finalizer registered (depends on sending_user, receiving_user)
    # Test runs with all fixtures ready
    # Test teardown order (LIFO for finalizers):
    #   1. empty_mailbox() from email fixture (last registered finalizer)
    #   2. delete_user() from receiving_user fixture (earlier finalizer)
    #   3. delete_user() from sending_user fixture (uses yield, so after finalizers)

    assert email in receiving_user.inbox


# ==============================================================================
# EXAMPLE: LIFO (Last In, First Out) EXECUTION ORDER
# ==============================================================================
# Finalizers are executed in LIFO order: the last one registered runs first
# This is DIFFERENT from fixture dependency order (which is also LIFO, but for fixtures)
#
# Example:
# def test_bar(fix_w_yield1, fix_w_yield2):
#     Setup order: fix_w_yield1 → fix_w_yield2 (left to right)
#     Test runs...
#     Teardown order: fix_w_yield2 → fix_w_yield1 (RIGHT TO LEFT, reverse order)
#
# Output when running: pytest -s test_finalizers.py
# test_bar          ← test runs
# after_yield_2     ← fix_w_yield2 teardown (RIGHT-MOST fixture, runs first)
# after_yield_1     ← fix_w_yield1 teardown (LEFT-MOST fixture, runs second)
#
# In our test_email_received(receiving_user, email):
#   Setup: mail_admin → sending_user → receiving_user → email (left to right)
#   Teardown: email → receiving_user → sending_user (RIGHT TO LEFT)
# ==============================================================================

# # content of test_finalizers.py
# import pytest


# def test_bar(fix_w_yield1, fix_w_yield2):
#     print("test_bar")


# @pytest.fixture
# def fix_w_yield1():
#     yield
#     print("after_yield_1")


# @pytest.fixture
# def fix_w_yield2():
#     yield
#     print("after_yield_2")

# $ pytest -s test_finalizers.py
# =========================== test session starts ============================
# platform linux -- Python 3.x.y, pytest-9.x.y, pluggy-1.x.y
# rootdir: /home/sweet/project
# collected 1 item

# test_finalizers.py test_bar
# .after_yield_2
# after_yield_1
