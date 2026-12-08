import pytest

from task_11_5 import Discount, PriceCalculator, legacy_price
from task_11_5_employee import EmployeeDiscount


@pytest.mark.parametrize("kind", ["regular", "vip", "student"])
@pytest.mark.parametrize("amount", [0, 1, 100, 99.99])
def test_behavior_preserved(kind, amount):
    assert PriceCalculator().price(kind, amount) == legacy_price(kind, amount)


def test_extension_without_changing_existing_code():
    calc = PriceCalculator()
    calc.register("employee", EmployeeDiscount())
    assert calc.price("employee", 100) == pytest.approx(70)
    assert calc.price("vip", 100) == 80      # старі типи не зачеплені


def test_unknown_kind_and_negative_amount():
    with pytest.raises(ValueError):
        PriceCalculator().price("alien", 10)
    with pytest.raises(ValueError):
        PriceCalculator().price("vip", -1)


def test_custom_strategy_inline():
    class Half(Discount):
        def apply(self, amount):
            return amount / 2

    assert PriceCalculator({"x": Half()}).price("x", 10) == 5
