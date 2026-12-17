class GradeCalculator:
    def validate(self, grades: list[int]) -> None:
        if not isinstance(grades, list) or not grades:
            raise ValueError("Grades must be a nonempty list")
        for grade in grades:
            if type(grade) is not int or not 0 <= grade <= 100:
                raise ValueError("Invalid grade")

    def average(self, grades: list[int]) -> float:
        self.validate(grades)
        return sum(grades) / len(grades)

    def ects(self, grades: list[int]) -> str:
        score = self.average(grades)
        if score >= 90:
            return "A"
        if score >= 82:
            return "B"
        if score >= 74:
            return "C"
        if score >= 64:
            return "D"
        if score >= 60:
            return "E"
        if score >= 35:
            return "FX"
        return "F"

    def is_passed(self, grades: list[int]) -> bool:
        return self.average(grades) >= 60
