import pytest

from shop.shopping_cart import ShoppingCart
from shop.order_service import OrderService


@pytest.fixture
def cart():
    result = ShoppingCart()
    result.add_item("Mouse", 30_000, 2)
    return result


@pytest.fixture
def order():
    return OrderService()


def test_initial_order_state(order):
    assert order.status() == "NEW"
    assert order.total() == 0


def test_create_order_with_paid_delivery(order, cart):
    order.create_order(cart, "Lviv, 1")
    assert order.status() == "CREATED"
    assert order.total() == 68_000


@pytest.mark.parametrize("address", [None, "", "   ", 123])
def test_create_order_rejects_invalid_address(order, cart, address):
    with pytest.raises(ValueError):
        order.create_order(cart, address)
    assert order.status() == "NEW"
    assert order.total() == 0


def test_create_order_rejects_empty_cart(order):
    with pytest.raises(ValueError):
        order.create_order(ShoppingCart(), "Lviv, 1")
    assert order.status() == "NEW"


def test_create_order_cannot_be_repeated(order, cart):
    order.create_order(cart, "Lviv, 1")
    with pytest.raises(ValueError):
        order.create_order(cart, "Kyiv, 2")
    assert order.status() == "CREATED"


@pytest.mark.parametrize("amount,expected", [
    (99_999, False),
    (100_000, True),
    (100_001, True),
])
def test_free_delivery_boundaries(order, amount, expected):
    assert order.is_free_delivery(amount) is expected


@pytest.mark.parametrize("amount", [-1, 1.5, True, "100000", None])
def test_delivery_rejects_invalid_amount(order, amount):
    with pytest.raises(ValueError):
        order.calculate_delivery(amount)


@pytest.mark.parametrize("amount,expected", [(99_999, 8_000), (100_000, 0), (100_001, 0)])
def test_calculate_delivery(order, amount, expected):
    assert order.calculate_delivery(amount) == expected


def test_confirm_order(order, cart):
    order.create_order(cart, "Lviv, 1")
    order.confirm()
    assert order.status() == "CONFIRMED"


def test_confirm_is_allowed_only_once(order, cart):
    with pytest.raises(ValueError):
        order.confirm()
    order.create_order(cart, "Lviv, 1")
    order.confirm()
    with pytest.raises(ValueError):
        order.confirm()
    assert order.status() == "CONFIRMED"


def test_cancel_created_order(order, cart):
    order.create_order(cart, "Lviv, 1")
    order.cancel()
    assert order.status() == "CANCELLED"


def test_confirmed_order_must_not_be_cancelled(order, cart):
    order.create_order(cart, "Lviv, 1")
    order.confirm()
    with pytest.raises(ValueError):
        order.cancel()
    assert order.status() == "CONFIRMED"


@pytest.mark.parametrize("action", ["confirm", "cancel"])
def test_terminal_states_reject_new_actions(order, cart, action):
    order.create_order(cart, "Lviv, 1")
    order.cancel()
    with pytest.raises(ValueError):
        getattr(order, action)()
    assert order.status() == "CANCELLED"
