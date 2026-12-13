import pytest

from shop.inventory import Inventory
from shop.product import Product


def test_add_new_product_and_get_quantity():
    inventory = Inventory()
    keyboard = Product("Keyboard", 1000)
    inventory.add_product(keyboard, 5)
    assert inventory.get_quantity(keyboard) == 5


def test_readding_product_increases_stock():
    inventory = Inventory()
    keyboard = Product("Keyboard", 1000)
    inventory.add_product(keyboard, 2)
    inventory.add_product(keyboard, 3)
    assert inventory.get_quantity(keyboard) == 5


def test_is_available_true_and_false():
    inventory = Inventory()
    keyboard = Product("Keyboard", 1000)
    inventory.add_product(keyboard, 5)
    assert inventory.is_available(keyboard, 3)
    assert not inventory.is_available(keyboard, 6)


def test_remove_product_reduces_stock():
    inventory = Inventory()
    keyboard = Product("Keyboard", 1000)
    inventory.add_product(keyboard, 5)
    inventory.remove_product(keyboard, 2)
    assert inventory.get_quantity(keyboard) == 3


def test_remove_too_many_raises():
    inventory = Inventory()
    keyboard = Product("Keyboard", 1000)
    inventory.add_product(keyboard, 2)
    with pytest.raises(ValueError, match="Not enough stock"):
        inventory.remove_product(keyboard, 3)


def test_missing_product_has_zero_quantity():
    inventory = Inventory()
    keyboard = Product("Keyboard", 1000)
    assert inventory.get_quantity(keyboard) == 0


@pytest.mark.parametrize("quantity", [0, -1, 1.5])
def test_invalid_inventory_quantity_raises(quantity):
    inventory = Inventory()
    keyboard = Product("Keyboard", 1000)
    with pytest.raises(ValueError, match="positive integer"):
        inventory.add_product(keyboard, quantity)


def test_negative_low_stock_limit_raises():
    with pytest.raises(ValueError, match="cannot be negative"):
        Inventory(-1)


def test_low_stock_products_include_limit_and_exclude_above_limit():
    inventory = Inventory(low_stock_limit=3)
    keyboard = Product("Keyboard", 1000)
    mouse = Product("Mouse", 500)
    inventory.add_product(keyboard, 3)
    inventory.add_product(mouse, 4)
    assert inventory.get_low_stock_products() == [keyboard]


def test_remove_last_unit_leaves_zero():
    inventory = Inventory()
    keyboard = Product("Keyboard", 1000)
    inventory.add_product(keyboard, 1)
    inventory.remove_product(keyboard, 1)
    assert inventory.get_quantity(keyboard) == 0
