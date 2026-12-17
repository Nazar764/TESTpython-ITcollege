class Calculator:
    def _check(self, a: float, b: float) -> None:
        if type(a) not in (int, float):
            raise TypeError("a must be a number")
        if type(b) not in (int, float):
            raise TypeError("b must be a number")

    def add(self, a: float, b: float) -> float:
        self._check(a, b)
        return a + b

    def subtract(self, a: float, b: float) -> float:
        self._check(a, b)
        return a - b

    def multiply(self, a: float, b: float) -> float:
        self._check(a, b)
        return a * b

    def divide(self, a: float, b: float) -> float:
        self._check(a, b)
        if b == 0:
            raise ZeroDivisionError("Division by zero")
        return a / b
