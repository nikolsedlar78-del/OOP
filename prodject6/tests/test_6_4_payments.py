import pytest
from lab6.payments import PaymentMethod, Card, PayPal, Crypto, cheapest


def test_card_pay():
    assert Card().pay(1000) == (1015.0, 15.0)


def test_paypal_pay():
    assert PayPal().pay(1000) == (1035.0, 35.0)
    assert PayPal().pay(100) == (108.0, 8.0)


def test_crypto_pay():
    assert Crypto().pay(1000) == (1005.0, 5.0)


def test_pay_returns_tuple_total_and_fee():
    total, fee = Card().pay(200)
    assert total == pytest.approx(203.0) and fee == pytest.approx(3.0)


def test_smallest_amount_rounds_fee_to_zero():
    total, fee = Crypto().pay(0.01)
    assert fee == 0 and total == pytest.approx(0.01)


def test_cheapest_is_crypto():
    methods = [Card(), PayPal(), Crypto()]
    assert isinstance(cheapest(methods, 500), Crypto)


def test_cheapest_depends_on_amount_with_custom_method():
    class Flat(PaymentMethod):
        def _fee(self, amount):
            return 0.5
    flat, card = Flat(), Card()
    assert cheapest([card, flat], 100) is flat   # 1.5 > 0.5
    assert cheapest([card, flat], 10) is card    # 0.15 < 0.5


def test_cheapest_tie_returns_first():
    a, b = Card(), Card()
    assert cheapest([a, b], 100) is a


def test_cheapest_empty():
    with pytest.raises(ValueError):
        cheapest([], 100)


def test_cheapest_single():
    p = PayPal()
    assert cheapest([p], 50) is p


@pytest.mark.parametrize("cls", [Card, PayPal, Crypto])
def test_isinstance_payment_method(cls):
    assert isinstance(cls(), PaymentMethod)


def test_base_not_implemented():
    with pytest.raises(NotImplementedError):
        PaymentMethod().pay(10)


@pytest.mark.parametrize("bad", [0, -5, "100", None, True])
def test_invalid_amount(bad):
    for m in (Card(), PayPal(), Crypto()):
        with pytest.raises(ValueError):
            m.pay(bad)


def test_cheapest_invalid_amount():
    with pytest.raises(ValueError):
        cheapest([Card()], -1)
