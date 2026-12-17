class DiscountCalculator:
    MAX_DISCOUNT = 20

    def base_discount(self, amount: int) -> int:
        if type(amount) is not int or amount < 0:
            raise ValueError("Invalid order amount")
        if amount >= 5000:
            return 15
        if amount >= 2000:
            return 10
        if amount >= 1000:
            return 5
        return 0

    def loyalty_discount(self, loyal: bool) -> int:
        if type(loyal) is not bool:
            raise ValueError("Invalid loyalty flag")
        return 10 if loyal else 0

    def total_discount(self, amount: int, loyal: bool = False) -> int:
        discount = self.base_discount(amount) + self.loyalty_discount(loyal)
        return min(discount, self.MAX_DISCOUNT)

    def final_price(self, amount: int, loyal: bool = False) -> float:
        percent = self.total_discount(amount, loyal)
        return round(amount * (100 - percent) / 100, 2)
