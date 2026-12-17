class ShoppingCart:
    def __init__(self) -> None:
        self._items: dict[str, tuple[int, int]] = {}
        self._discount = 0

    def add_item(self, name: str, price: int, quantity: int = 1) -> None:
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Invalid name")
        if type(price) is not int or price <= 0:
            raise ValueError("Invalid price")
        if type(quantity) is not int or quantity <= 0:
            raise ValueError("Invalid quantity")
        if name in self._items:
            old_price, old_quantity = self._items[name]
            if price != old_price:
                raise ValueError("Price mismatch")
            quantity += old_quantity
        self._items[name] = (price, quantity)

    def remove_item(self, name: str) -> None:
        if not isinstance(name, str) or name not in self._items:
            raise ValueError("Item not found")
        del self._items[name]

    def update_quantity(self, name: str, quantity: int) -> None:
        if not isinstance(name, str) or name not in self._items:
            raise ValueError("Item not found")
        if type(quantity) is not int or quantity <= 0:
            raise ValueError("Invalid quantity")
        price, _ = self._items[name]
        self._items[name] = (price, quantity)

    def item_count(self) -> int:
        return sum(q for _, q in self._items.values())

    def subtotal(self) -> int:
        return sum(p * q for p, q in self._items.values())

    def apply_discount(self, percent: int) -> None:
        if type(percent) is not int or not 0 <= percent <= 30:
            raise ValueError("Invalid discount")
        self._discount = percent

    def total(self) -> int:
        return self.subtotal() - self.subtotal() * self._discount // 100

    def clear(self) -> None:
        self._items.clear()
        self._discount = 0
