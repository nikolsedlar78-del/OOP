import pytest

from task_11_9 import (Employee, InMemoryEmployeeRepository, LegacyEmployee,
                       PayslipFormatter, Payroll, SalaryStrategy,
                       UnknownPositionError, default_strategies)


def make():
    repo = InMemoryEmployeeRepository()
    return Payroll(default_strategies(), repo, PayslipFormatter()), repo


@pytest.mark.parametrize("pos", ["developer", "manager", "intern"])
def test_behavior_preserved(pos):
    old = LegacyEmployee("Ola", pos, 1000)
    old_db = {}
    old.save_to_db(old_db)
    payroll, repo = make()
    slip = payroll.process(Employee("Ola", pos, 1000))
    assert slip == old.payslip() and repo.db == old_db


def test_zero_base():
    payroll, repo = make()
    assert payroll.process(Employee("Z", "intern", 0)).endswith("0.00")
    assert repo.db["Z"]["salary"] == 0


def test_unknown_position():
    payroll, repo = make()
    with pytest.raises(UnknownPositionError) as e:
        payroll.process(Employee("X", "ceo", 1))
    assert e.value.position == "ceo" and repo.db == {}


def test_open_for_extension_new_position():
    class Tester(SalaryStrategy):
        def calculate(self, base):
            return base * 1.1

    strategies = {**default_strategies(), "tester": Tester()}
    repo = InMemoryEmployeeRepository()
    slip = Payroll(strategies, repo, PayslipFormatter()).process(Employee("T", "tester", 100))
    assert slip == "Payslip: T (tester) - 110.00"


def test_fake_repository_is_substitutable():
    class Spy(InMemoryEmployeeRepository):
        calls = 0

        def save(self, employee, salary):
            Spy.calls += 1
            super().save(employee, salary)

    Payroll(default_strategies(), Spy(), PayslipFormatter()).process(Employee("A", "intern", 10))
    assert Spy.calls == 1
