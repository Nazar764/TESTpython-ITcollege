import pytest

from shop.cart import ShoppingCart
from shop.product import Product


def test_new_cart_is_empty():
    cart = ShoppingCart()
    assert cart.is_empty()
    assert cart.get_item_count() == 0
    assert cart.get_total() == 0


def test_add_one_product():
    cart = ShoppingCart()
    keyboard = Product("Keyboard", 1000)
    cart.add_product(keyboard, 2)
    assert cart.get_items()[keyboard] == 2


def test_add_two_different_products():
    cart = ShoppingCart()
    keyboard = Product("Keyboard", 1000)
    mouse = Product("Mouse", 500)
    cart.add_product(keyboard)
    cart.add_product(mouse)
    assert cart.get_item_count() == 2


def test_readding_same_product_increases_quantity():
    cart = ShoppingCart()
    keyboard = Product("Keyboard", 1000)
    cart.add_product(keyboard)
    cart.add_product(keyboard, 2)
    assert cart.get_items()[keyboard] == 3


def test_get_total_and_quantity_for_one_product():
    cart = ShoppingCart()
    keyboard = Product("Keyboard", 1000)
    cart.add_product(keyboard, 3)
    assert cart.get_total() == 3000
    assert cart.get_item_count() == 3


def test_remove_product_completely():
    cart = ShoppingCart()
    keyboard = Product("Keyboard", 1000)
    cart.add_product(keyboard, 2)
    cart.remove_product(keyboard)
    assert cart.is_empty()


def test_remove_product_partially():
    cart = ShoppingCart()
    keyboard = Product("Keyboard", 1000)
    cart.add_product(keyboard, 3)
    cart.remove_product(keyboard, 1)
    assert cart.get_items()[keyboard] == 2


def test_remove_last_units_partially():
    cart = ShoppingCart()
    keyboard = Product("Keyboard", 1000)
    cart.add_product(keyboard, 2)
    cart.remove_product(keyboard, 2)
    assert cart.is_empty()


def test_remove_more_than_available_raises():
    cart = ShoppingCart()
    keyboard = Product("Keyboard", 1000)
    cart.add_product(keyboard, 1)
    with pytest.raises(ValueError, match="Cannot remove"):
        cart.remove_product(keyboard, 2)


def test_remove_product_not_in_cart_raises():
    cart = ShoppingCart()
    keyboard = Product("Keyboard", 1000)
    with pytest.raises(ValueError, match="not in cart"):
        cart.remove_product(keyboard)


@pytest.mark.parametrize("quantity", [0, -1, 1.5])
def test_invalid_cart_quantity_raises(quantity):
    cart = ShoppingCart()
    keyboard = Product("Keyboard", 1000)
    with pytest.raises(ValueError, match="positive integer"):
        cart.add_product(keyboard, quantity)


def test_coupon_and_discount_calculation():
    cart = ShoppingCart()
    monitor = Product("Monitor", 10000, discount_percent=10)
    cart.add_product(monitor, 2)
    cart.set_coupon(10)
    assert cart.get_total() == 16200


def test_coupon_above_limit_raises():
    cart = ShoppingCart()
    with pytest.raises(ValueError, match="between 0 and 20"):
        cart.set_coupon(21)


def test_clear_resets_items_and_coupon():
    cart = ShoppingCart()
    keyboard = Product("Keyboard", 1000)
    cart.add_product(keyboard)
    cart.set_coupon(10)
    cart.clear()
    assert cart.is_empty()
    assert cart.get_total() == 0


def test_get_items_returns_copy():
    cart = ShoppingCart()
    keyboard = Product("Keyboard", 1000)
    cart.add_product(keyboard, 2)
    items = cart.get_items()
    items[keyboard] = 99
    assert cart.get_items()[keyboard] == 2
