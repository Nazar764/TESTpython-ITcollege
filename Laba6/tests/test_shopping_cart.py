import pytest

from shop.shopping_cart import ShoppingCart


@pytest.fixture
def cart():
    return ShoppingCart()


def test_add_one_and_multiple_items(cart):
    cart.add_item("Mouse", 30_000, 2)
    cart.add_item("Keyboard", 50_000, 1)
    assert cart.item_count() == 3
    assert cart.subtotal() == 110_000


@pytest.mark.parametrize("name,price,quantity", [
    ("", 100, 1),
    ("   ", 100, 1),
    (None, 100, 1),
    ("Mouse", 0, 1),
    ("Mouse", -1, 1),
    ("Mouse", 2.5, 1),
    ("Mouse", True, 1),
    ("Mouse", 100, 0),
    ("Mouse", 100, -1),
    ("Mouse", 100, 1.5),
    ("Mouse", 100, True),
])
def test_invalid_add_data_preserves_empty_cart(cart, name, price, quantity):
    with pytest.raises(ValueError):
        cart.add_item(name, price, quantity)
    assert cart.item_count() == 0


def test_repeat_item_increases_quantity(cart):
    cart.add_item("Mouse", 30_000, 2)
    cart.add_item("Mouse", 30_000, 3)
    assert cart.item_count() == 5
    assert cart.subtotal() == 150_000


def test_repeat_item_with_different_price_fails(cart):
    cart.add_item("Mouse", 30_000, 2)
    with pytest.raises(ValueError):
        cart.add_item("Mouse", 31_000, 1)
    assert cart.item_count() == 2


@pytest.mark.parametrize("name", ["", "   ", None, "Missing"])
def test_remove_or_update_missing_item_fails(cart, name):
    cart.add_item("Mouse", 30_000, 1)
    with pytest.raises(ValueError):
        cart.remove_item(name)
    with pytest.raises(ValueError):
        cart.update_quantity(name, 2)
    assert cart.item_count() == 1


def test_update_quantity_and_remove_item(cart):
    cart.add_item("Mouse", 30_000, 2)
    cart.update_quantity("Mouse", 1)
    assert cart.item_count() == 1
    cart.remove_item("Mouse")
    assert cart.item_count() == 0
    assert cart.subtotal() == 0


@pytest.mark.parametrize("quantity", [0, -1, 1.5, True])
def test_update_quantity_rejects_invalid_value(cart, quantity):
    cart.add_item("Mouse", 30_000, 2)
    with pytest.raises(ValueError):
        cart.update_quantity("Mouse", quantity)
    assert cart.item_count() == 2


@pytest.mark.parametrize("percent", [-1, 31, 1.5, True, "10"])
def test_invalid_discount_does_not_change_previous_discount(cart, percent):
    cart.apply_discount(10)
    with pytest.raises(ValueError):
        cart.apply_discount(percent)

    cart.add_item("Mouse", 30_000, 2)
    assert cart.total() == 54_000


@pytest.mark.parametrize("percent,expected", [(0, 60_000), (20, 48_000), (30, 42_000)])
def test_discount_calculation(cart, percent, expected):
    cart.add_item("Mouse", 30_000, 2)
    cart.apply_discount(percent)
    assert cart.total() == expected


def test_clear_resets_items_and_discount(cart):
    cart.add_item("Mouse", 30_000, 2)
    cart.apply_discount(20)
    cart.clear()
    assert cart.item_count() == 0
    assert cart.subtotal() == 0
    assert cart.total() == 0
