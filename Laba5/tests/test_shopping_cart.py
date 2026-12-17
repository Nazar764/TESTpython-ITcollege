import pytest

from app.shopping_cart import ShoppingCart


@pytest.fixture
def cart():
    return ShoppingCart()


def test_new_cart_total(cart):
    assert cart.total() == 0


def test_add_two_products(cart):
    cart.add("A", 10, 2)
    cart.add("B", 20, 1)
    assert cart.total() == 40


def test_add_existing_product_increases_quantity(cart):
    cart.add("A", 10, 2)
    cart.add("A", 10, 1)
    assert cart.total() == 30


def test_price_mismatch_preserves_total(cart):
    cart.add("A", 10, 2)
    with pytest.raises(ValueError):
        cart.add("A", 11, 1)
    assert cart.total() == 20


@pytest.mark.parametrize("name,price,quantity", [
    ("", 10, 1), ("   ", 10, 1), ("A", 0, 1),
    ("A", -1, 1), ("A", 10, 0), ("A", 10, -1),
    ("A", 10, 1.5), ("A", 1.5, 1),
])
def test_add_rejects_invalid_values(cart, name, price, quantity):
    with pytest.raises(ValueError):
        cart.add(name, price, quantity)
    assert cart.total() == 0


def test_update_quantity(cart):
    cart.add("A", 10, 2)
    cart.update_quantity("A", 1)
    assert cart.total() == 10


def test_update_quantity_rejects_zero(cart):
    cart.add("A", 10, 2)
    with pytest.raises(ValueError):
        cart.update_quantity("A", 0)
    assert cart.total() == 20


def test_update_missing_product(cart):
    with pytest.raises(KeyError):
        cart.update_quantity("B", 1)


def test_remove_and_missing_product(cart):
    cart.add("A", 10, 1)
    cart.remove("A")
    assert cart.total() == 0
    with pytest.raises(KeyError):
        cart.remove("B")


def test_clear(cart):
    cart.add("A", 10, 2)
    cart.add("B", 20, 1)
    cart.clear()
    assert cart.total() == 0
