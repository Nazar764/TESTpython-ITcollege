class ShoppingCart:
    def __init__(self):
        self._items = {}

    def _check_quantity(self, quantity: int) -> None:
        if type(quantity) is not int or quantity <= 0:
            raise ValueError("Invalid quantity")

    def add(self, name: str, price: int, quantity: int = 1) -> None:
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Invalid product name")
        if type(price) is not int or price <= 0:
            raise ValueError("Invalid price")
        self._check_quantity(quantity)
        if name in self._items:
            item = self._items[name]
            if item["price"] != price:
                raise ValueError("Price mismatch")
            item["quantity"] += quantity
        else:
            self._items[name] = {"price": price, "quantity": quantity}

    def remove(self, name: str) -> None:
        if name not in self._items:
            raise KeyError(name)
        del self._items[name]

    def update_quantity(self, name: str, quantity: int) -> None:
        if name not in self._items:
            raise KeyError(name)
        self._check_quantity(quantity)
        self._items[name]["quantity"] = quantity

    def total(self) -> int:
        result = 0
        for item in self._items.values():
            result += item["price"] * item["quantity"]
        return result

    def clear(self) -> None:
        self._items.clear()
