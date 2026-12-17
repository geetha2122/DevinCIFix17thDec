import pytest
from banking import BankAccount


def test_withdraw_within_balance():
    account = BankAccount(100)
    account.withdraw(40)
    assert account.balance == 60


def test_withdraw_more_than_balance_raises_error():
    account = BankAccount(50)
    with pytest.raises(ValueError):
        account.withdraw(100)


def test_withdraw_negative_amount_raises_error():
    account = BankAccount(100)
    with pytest.raises(ValueError):
        account.withdraw(-20)


def test_withdraw_zero_raises_error():
    account = BankAccount(100)
    with pytest.raises(ValueError):
        account.withdraw(0)


def test_balance_never_goes_negative():
    account = BankAccount(30)
    with pytest.raises(ValueError):
        account.withdraw(50)
    assert account.balance == 30
