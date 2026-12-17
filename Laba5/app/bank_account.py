class BankAccount:
    def __init__(self, balance: int = 0):
        if type(balance) is not int or balance < 0:
            raise ValueError("Invalid initial balance")
        self._balance = balance

    def _check_amount(self, amount: int) -> None:
        if type(amount) is not int or amount <= 0:
            raise ValueError("Amount must be positive")

    def deposit(self, amount: int) -> None:
        self._check_amount(amount)
        self._balance += amount

    def withdraw(self, amount: int) -> None:
        if not self.can_withdraw(amount):
            raise ValueError("Insufficient funds")
        self._balance -= amount

    def can_withdraw(self, amount: int) -> bool:
        self._check_amount(amount)
        return amount <= self._balance

    def get_balance(self) -> int:
        return self._balance
