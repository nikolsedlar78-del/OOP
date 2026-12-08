import pytest

from task_11_10 import (EmailFormat, FakeNotifier, InMemoryUserRepository,
                        MinPasswordLength, NonEmptyName, RegistrationError,
                        RegistrationService, UniqueEmail, User, ValidationError,
                        Validator)


def build(extra=()):
    repo, notifier = InMemoryUserRepository(), FakeNotifier()
    rules = [NonEmptyName(), EmailFormat(), MinPasswordLength(8), UniqueEmail(repo), *extra]
    return RegistrationService(rules, repo, notifier), repo, notifier


def test_success_saves_and_notifies():
    svc, repo, notifier = build()
    u = User("Ola", "o@a.com", "12345678")
    svc.register(u)
    assert repo.users == [u]
    assert notifier.sent == [("o@a.com", "Вітаємо, Ola!")]


def test_password_length_boundary():
    svc, repo, _ = build()
    svc.register(User("A", "a@a.com", "x" * 8))          # межа — ОК
    with pytest.raises(RegistrationError):
        svc.register(User("B", "b@a.com", "x" * 7))


def test_all_errors_collected_and_nothing_saved():
    svc, repo, notifier = build()
    with pytest.raises(RegistrationError) as e:
        svc.register(User("", "bad", "1"))
    assert {x.field for x in e.value.errors} == {"name", "email", "password"}
    assert repo.users == [] and notifier.sent == []


def test_duplicate_email():
    svc, repo, _ = build()
    svc.register(User("A", "a@a.com", "12345678"))
    with pytest.raises(RegistrationError) as e:
        svc.register(User("B", "a@a.com", "12345678"))
    assert e.value.errors[0].message == "email уже зайнятий"
    assert len(repo.users) == 1


def test_new_rule_without_changing_service():
    class NoDigitsInName(Validator):
        def validate(self, user):
            if any(c.isdigit() for c in user.name):
                raise ValidationError("name", "цифри заборонені")

    svc, repo, _ = build(extra=[NoDigitsInName()])
    with pytest.raises(RegistrationError):
        svc.register(User("R2D2", "r@a.com", "12345678"))
    svc.register(User("Ola", "o@a.com", "12345678"))
    assert len(repo.users) == 1
