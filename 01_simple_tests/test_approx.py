# Use pytest.approx() to compare floating-point values that may have small
# rounding errors.


import pytest


def test_sum():
    assert (0.1 + 0.2) == pytest.approx(0.3)
