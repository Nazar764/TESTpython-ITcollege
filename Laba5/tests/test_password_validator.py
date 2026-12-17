import pytest

from app.password_validator import PasswordValidator


@pytest.fixture
def validator():
    return PasswordValidator()


@pytest.mark.parametrize("password,expected", [("Abcde1!", False), ("Abcdef1!", True)])
def test_has_min_length(validator, password, expected):
    assert validator.has_min_length(password) is expected


@pytest.mark.parametrize("password,expected", [("abc", False), ("abC", True)])
def test_has_uppercase(validator, password, expected):
    assert validator.has_uppercase(password) is expected


@pytest.mark.parametrize("password,expected", [("abc", False), ("ab1", True)])
def test_has_digit(validator, password, expected):
    assert validator.has_digit(password) is expected


@pytest.mark.parametrize("password,expected", [("abc", False), ("a!", True), ("a_", False)])
def test_has_special(validator, password, expected):
    assert validator.has_special(password) is expected


@pytest.mark.parametrize("password,expected", [
    ("Abcdef1!", True),
    ("Abcde1!", False),
    ("abcdef1!", False),
    ("Abcdefg!", False),
    ("Abcdef12", False),
    ("", False),
])
def test_is_valid(validator, password, expected):
    assert validator.is_valid(password) is expected


def test_is_valid_rejects_none(validator):
    with pytest.raises(TypeError):
        validator.is_valid(None)
