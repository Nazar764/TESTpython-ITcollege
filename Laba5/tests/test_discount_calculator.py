import pytest

from app.discount_calculator import DiscountCalculator


@pytest.fixture
def discount():
    return DiscountCalculator()


@pytest.mark.parametrize("amount,expected", [
    (0, 0), (999, 0), (1000, 5), (1999, 5),
    (2000, 10), (4999, 10), (5000, 15),
])
def test_base_discount(discount, amount, expected):
    assert discount.base_discount(amount) == expected


@pytest.mark.parametrize("amount", [-1, 1.5, "1000", True])
def test_base_discount_rejects_invalid_amount(discount, amount):
    with pytest.raises(ValueError):
        discount.base_discount(amount)


@pytest.mark.parametrize("loyal,expected", [(True, 10), (False, 0)])
def test_loyalty_discount(discount, loyal, expected):
    assert discount.loyalty_discount(loyal) == expected


def test_loyalty_discount_rejects_integer(discount):
    with pytest.raises(ValueError):
        discount.loyalty_discount(1)


@pytest.mark.parametrize("amount,loyal,expected", [
    (1000, True, 15), (5000, True, 20), (2000, True, 20),
])
def test_total_discount(discount, amount, loyal, expected):
    assert discount.total_discount(amount, loyal) == expected


@pytest.mark.parametrize("amount,loyal,expected", [
    (1000, False, 950), (5000, True, 4000), (0, False, 0),
])
def test_final_price(discount, amount, loyal, expected):
    assert discount.final_price(amount, loyal) == expected


def test_final_price_rejects_negative_amount(discount):
    with pytest.raises(ValueError):
        discount.final_price(-1)


def test_final_price_rejects_invalid_loyal_flag(discount):
    with pytest.raises(ValueError):
        discount.final_price(1000, "yes")
