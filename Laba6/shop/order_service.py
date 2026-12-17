from shop.shopping_cart import ShoppingCart


class OrderService:
    def __init__(self) -> None:
        self._status = "NEW"
        self._amount = 0
        self._delivery = 0

    def create_order(self, cart: ShoppingCart, address: str) -> None:
        if self._status != "NEW":
            raise ValueError("Order already created")
        if cart.item_count() == 0:
            raise ValueError("Empty cart")
        if not isinstance(address, str) or not address.strip():
            raise ValueError("Invalid address")
        self._amount = cart.total()
        self._delivery = self.calculate_delivery(self._amount)
        self._status = "CREATED"

    def is_free_delivery(self, amount: int) -> bool:
        if type(amount) is not int or amount < 0:
            raise ValueError("Invalid amount")
        return amount >= 100_000

    def calculate_delivery(self, amount: int) -> int:
        return 0 if self.is_free_delivery(amount) else 8_000

    def total(self) -> int:
        return self._amount + self._delivery

    def confirm(self) -> None:
        if self._status != "CREATED":
            raise ValueError("Cannot confirm order")
        self._status = "CONFIRMED"

    def cancel(self) -> None:
        if self._status != "CREATED":
            raise ValueError("Cannot cancel order")
        self._status = "CANCELLED"

    def status(self) -> str:
        return self._status
