import pytest

from app.calculator import Calculator


@pytest.fixture
def calculator():
    return Calculator()


@pytest.mark.parametrize("a,b,expected", [(2, 3, 5), (-2, 2, 0)])
def test_add(calculator, a, b, expected):
    assert calculator.add(a, b) == expected


def test_subtract(calculator):
    assert calculator.subtract(2, 3) == -1


@pytest.mark.parametrize("a,b,expected", [(-2, 3, -6), (5, 0, 0)])
def test_multiply(calculator, a, b, expected):
    assert calculator.multiply(a, b) == expected


@pytest.mark.parametrize("a,b,expected", [(-6, 3, -2), (1, 2, 0.5)])
def test_divide(calculator, a, b, expected):
    assert calculator.divide(a, b) == pytest.approx(expected)


def test_divide_by_zero(calculator):
    with pytest.raises(ZeroDivisionError):
        calculator.divide(10, 0)


@pytest.mark.parametrize("a,b", [("2", 3), (2, "3"), (True, 2), (2, None)])
def test_calculator_rejects_non_numbers(calculator, a, b):
    with pytest.raises(TypeError):
        calculator.add(a, b)
