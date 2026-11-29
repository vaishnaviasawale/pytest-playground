import pytest


def f():
    raise SystemExit(1)


def test_myself():
    # 'raises' helper asserts that some code raises an exception
    with pytest.raises(SystemExit):
        f()
