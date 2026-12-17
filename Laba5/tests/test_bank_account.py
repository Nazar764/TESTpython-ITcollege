import pytest

from app.bank_account import BankAccount


@pytest.fixture
def account():
    return BankAccount(100)


def test_initial_balance_defaults_to_zero():
    assert BankAccount().get_balance() == 0


@pytest.mark.parametrize("balance", [-1, 1.5, "100", True])
def test_initial_balance_rejects_invalid_values(balance):
    with pytest.raises(ValueError):
        BankAccount(balance)


def test_initial_balance_accepts_positive_integer():
    assert BankAccount(100).get_balance() == 100


def test_deposit(account):
    account.deposit(50)
    assert account.get_balance() == 150


def test_withdraw_exact_balance(account):
    account.withdraw(100)
    assert account.get_balance() == 0


@pytest.mark.parametrize("amount,expected", [(100, True), (101, False), (1, True)])
def test_can_withdraw(account, amount, expected):
    assert account.can_withdraw(amount) is expected


def test_withdraw_over_balance_preserves_balance(account):
    with pytest.raises(ValueError):
        account.withdraw(101)
    assert account.get_balance() == 100


@pytest.mark.parametrize("operation", ["deposit", "withdraw"])
@pytest.mark.parametrize("amount", [0, -1, 1.5, True])
def test_mutating_operations_reject_invalid_amount(account, operation, amount):
    with pytest.raises(ValueError):
        getattr(account, operation)(amount)
    assert account.get_balance() == 100


def test_can_withdraw_rejects_invalid_amount(account):
    with pytest.raises(ValueError):
        account.can_withdraw(0)
