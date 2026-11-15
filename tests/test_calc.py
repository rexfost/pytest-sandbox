import pytest

from sandbox.calc import add, divide, mean


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [
        (1, 2, 3),
        (-1, 1, 0),
        (0.1, 0.2, 0.30000000000000004),
    ],
)
def test_add(a, b, expected):
    assert add(a, b) == expected


def test_add_floats_with_approx():
    assert add(0.1, 0.2) == pytest.approx(0.3)


def test_divide():
    assert divide(7, 2) == 3.5


def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError, match="cannot divide"):
        divide(1, 0)


def test_mean():
    assert mean([2, 4, 9]) == 5


def test_mean_floats():
    assert mean([0.1, 0.2, 0.3]) == pytest.approx(0.2)


def test_mean_empty():
    with pytest.raises(ValueError):
        mean([])