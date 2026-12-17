import pytest

from shop.shopping_cart import ShoppingCart
from shop.order_service import OrderService


def test_it01_create_confirm_real_components():
    cart = ShoppingCart()
    cart.add_item("Mouse", 30_000)
    cart.add_item("Keyboard", 30_000)

    order = OrderService()
    order.create_order(cart, "Lviv, 1")
    assert order.status() == "CREATED"
    assert order.total() == 68_000

    order.confirm()
    assert order.status() == "CONFIRMED"


def test_it02_discount_and_free_delivery_real_components():
    cart = ShoppingCart()
    cart.add_item("Laptop", 110_000, 1)
    cart.apply_discount(20)

    order = OrderService()
    order.create_order(cart, "Kyiv, 10")

    assert cart.total() == 88_000
    assert order.status() == "CREATED"
    assert order.total() == 96_000


def test_it03_empty_cart_preserves_order_state():
    cart = ShoppingCart()
    order = OrderService()

    with pytest.raises(ValueError):
        order.create_order(cart, "Lviv, 1")

    assert order.status() == "NEW"
    assert order.total() == 0


def test_created_amount_is_fixed_when_cart_changes():
    cart = ShoppingCart()
    cart.add_item("Mouse", 30_000, 2)
    order = OrderService()
    order.create_order(cart, "Lviv, 1")

    cart.clear()
    assert order.status() == "CREATED"
    assert order.total() == 68_000
