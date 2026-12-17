import pytest

from app.grade_calculator import GradeCalculator


@pytest.fixture
def grades():
    return GradeCalculator()


@pytest.mark.parametrize("value,valid", [([0, 100], True), ([], False), ([-1], False), ([101], False), ([1.5], False), (None, False)])
def test_validate(grades, value, valid):
    if valid:
        assert grades.validate(value) is None
    else:
        with pytest.raises(ValueError):
            grades.validate(value)


@pytest.mark.parametrize("values,expected", [([0, 100], 50), ([60, 61], 60.5)])
def test_average(grades, values, expected):
    assert grades.average(values) == pytest.approx(expected)


@pytest.mark.parametrize("values,expected", [
    ([90], "A"), ([89], "B"), ([82], "B"), ([81], "C"),
    ([74], "C"), ([73], "D"), ([64], "D"), ([63], "E"),
    ([60], "E"), ([59], "FX"), ([35], "FX"), ([34], "F"),
])
def test_ects_boundaries(grades, values, expected):
    assert grades.ects(values) == expected


@pytest.mark.parametrize("values,expected", [([59], False), ([60], True), ([59, 60], False)])
def test_is_passed(grades, values, expected):
    assert grades.is_passed(values) is expected


@pytest.mark.parametrize("method", ["average", "ects", "is_passed"])
def test_empty_list_rejected_by_all_calculations(grades, method):
    with pytest.raises(ValueError):
        getattr(grades, method)([])
