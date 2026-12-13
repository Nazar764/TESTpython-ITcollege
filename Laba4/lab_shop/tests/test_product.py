import pytest

from shop.product import Product


def test_product_created_with_valid_data():
    product = Product("Keyboard", 1000, "Electronics")
    assert product.name == "Keyboard"
    assert product.price == 1000
    assert product.category == "Electronics"


@pytest.mark.parametrize("name", ["", "   "])
def test_empty_product_name_raises(name):
    with pytest.raises(ValueError, match="name"):
        Product(name, 1000)


@pytest.mark.parametrize("price", [0, -1])
def test_invalid_price_raises(price):
    with pytest.raises(ValueError, match="greater than zero"):
        Product("Keyboard", price)


def test_empty_category_raises():
    with pytest.raises(ValueError, match="Category"):
        Product("Keyboard", 1000, "   ")


def test_set_discount_changes_final_price():
    product = Product("Keyboard", 1000)
    product.set_discount(10)
    assert product.get_final_price() == 900


def test_zero_discount_keeps_price():
    product = Product("Keyboard", 1000)
    product.set_discount(0)
    assert product.get_final_price() == 1000


@pytest.mark.parametrize("discount", [-1, 51])
def test_invalid_discount_raises(discount):
    with pytest.raises(ValueError, match="between 0 and 50"):
        Product("Keyboard", 1000, discount_percent=discount)


def test_category_check_is_case_insensitive():
    product = Product("Keyboard", 1000, "Electronics")
    assert product.is_in_category("electronics") is True
    assert product.is_in_category("Office") is False
