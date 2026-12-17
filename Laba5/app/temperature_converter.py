import math


class TemperatureConverter:
    def _validate(self, value: float, minimum: float) -> None:
        if type(value) not in (int, float):
            raise ValueError("Temperature must be a number")
        if not math.isfinite(value) or value < minimum:
            raise ValueError("Invalid temperature")

    def celsius_to_fahrenheit(self, c: float) -> float:
        self._validate(c, -273.15)
        return c * 9 / 5 + 32

    def fahrenheit_to_celsius(self, f: float) -> float:
        self._validate(f, -459.67)
        return (f - 32) * 5 / 9

    def celsius_to_kelvin(self, c: float) -> float:
        self._validate(c, -273.15)
        return c + 273.15

    def kelvin_to_celsius(self, k: float) -> float:
        self._validate(k, 0)
        return k - 273.15
