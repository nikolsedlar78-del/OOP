import pytest
from task_9_1 import (Account, AccountClosedError, BankError,
                      InsufficientFundsError)


def test_deposit_and_withdraw():
    acc = Account(100)
    acc.deposit(50)
    acc.withdraw(30)
    assert acc.balance == 120


def test_withdraw_entire_balance_boundary():
    acc = Account(10)
    acc.withdraw(10)
    assert acc.balance == 0


def test_insufficient_funds_attributes():
    acc = Account(10)
    with pytest.raises(InsufficientFundsError) as info:
        acc.withdraw(25)
    assert info.value.balance == 10
    assert info.value.needed == 25
    assert acc.balance == 10


def test_closed_account_raises():
    acc = Account(5)
    acc.close()
    with pytest.raises(AccountClosedError):
        acc.deposit(1)
    with pytest.raises(AccountClosedError):
        acc.close()


def test_invalid_amount():
    with pytest.raises(ValueError):
        Account(10).deposit(0)


def test_except_bankerror_catches_all():
    caught = []
    acc = Account(1)
    for action in (lambda: acc.withdraw(5), lambda: (acc.close(), acc.deposit(1))):
        try:
            action()
        except BankError as e:
            caught.append(type(e))
    assert caught == [InsufficientFundsError, AccountClosedError]
