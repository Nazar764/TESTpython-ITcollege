import math

import pytest

from app.temperature_converter import TemperatureConverter


@pytest.fixture
def converter():
    return TemperatureConverter()


@pytest.mark.parametrize("c,expected", [(0, 32), (-273.15, -459.67)])
def test_celsius_to_fahrenheit(converter, c, expected):
    assert converter.celsius_to_fahrenheit(c) == pytest.approx(expected)


@pytest.mark.parametrize("f,expected", [(32, 0), (-459.67, -273.15)])
def test_fahrenheit_to_celsius(converter, f, expected):
    assert converter.fahrenheit_to_celsius(f) == pytest.approx(expected)


@pytest.mark.parametrize("c,expected", [(0, 273.15), (-273.15, 0)])
def test_celsius_to_kelvin(converter, c, expected):
    assert converter.celsius_to_kelvin(c) == pytest.approx(expected)


@pytest.mark.parametrize("k,expected", [(273.15, 0), (0, -273.15)])
def test_kelvin_to_celsius(converter, k, expected):
    assert converter.kelvin_to_celsius(k) == pytest.approx(expected)


@pytest.mark.parametrize("method,value", [
    ("celsius_to_fahrenheit", -274),
    ("celsius_to_kelvin", -274),
    ("fahrenheit_to_celsius", -460),
    ("kelvin_to_celsius", -1),
])
def test_below_absolute_zero(converter, method, value):
    with pytest.raises(ValueError):
        getattr(converter, method)(value)


@pytest.mark.parametrize("value", ["0", math.nan, math.inf, -math.inf, None, True])
def test_invalid_kelvin_value(converter, value):
    with pytest.raises(ValueError):
        converter.kelvin_to_celsius(value)
