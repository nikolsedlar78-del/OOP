import pytest
from lab5.accounts import Account, SavingsAccount, CheckingAccount, InsufficientFundsError


def test_account_withdraw():
    a = Account(100)
    a.withdraw(30)
    assert a.balance == 70


def test_account_withdraw_all_boundary():
    a = Account(100)
    a.withdraw(100)
    assert a.balance == 0


def test_account_overdraw_fails():
    with pytest.raises(InsufficientFundsError):
        Account(50).withdraw(51)


def test_savings_add_interest():
    s = SavingsAccount(1000, 0.1)
    assert s.add_interest() == pytest.approx(100)
    assert s.balance == pytest.approx(1100)


def test_savings_zero_balance_interest():
    assert SavingsAccount(0, 0.5).add_interest() == 0


def test_savings_inherits_withdraw_limit():
    with pytest.raises(InsufficientFundsError):
        SavingsAccount(10, 0.1).withdraw(11)


def test_checking_withdraw_within_balance():
    c = CheckingAccount(100, 50)
    c.withdraw(80)
    assert c.balance == 20


def test_checking_overdraft_allowed():
    c = CheckingAccount(100, 50)
    c.withdraw(150)
    assert c.balance == -50


def test_checking_beyond_overdraft_fails_and_keeps_balance():
    c = CheckingAccount(100, 50)
    with pytest.raises(InsufficientFundsError):
        c.withdraw(151)
    assert c.balance == 100


def test_checking_zero_limit_behaves_like_account():
    with pytest.raises(InsufficientFundsError):
        CheckingAccount(10, 0).withdraw(11)


@pytest.mark.parametrize("obj", [SavingsAccount(), CheckingAccount()])
def test_isinstance_account(obj):
    assert isinstance(obj, Account)


def test_savings_is_not_checking():
    assert not isinstance(SavingsAccount(), CheckingAccount)


@pytest.mark.parametrize("bad", [0, -10, "5", None])
def test_invalid_withdraw_amount(bad):
    for acc in (Account(100), CheckingAccount(100, 10)):
        with pytest.raises(ValueError):
            acc.withdraw(bad)


def test_negative_initial_balance():
    with pytest.raises(ValueError):
        Account(-1)


def test_invalid_rate():
    with pytest.raises(ValueError):
        SavingsAccount(100, 1.5)
    with pytest.raises(ValueError):
        SavingsAccount(100, -0.1)


def test_negative_overdraft_limit():
    with pytest.raises(ValueError):
        CheckingAccount(100, -1)
