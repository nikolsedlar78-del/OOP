import pytest
from lab6.notifiers import Notifier, EmailNotifier, SmsNotifier, PushNotifier, broadcast


def test_email():
    assert EmailNotifier().send("a@b.c", "Hello") == "Email to a@b.c: Hello"


def test_push():
    assert PushNotifier().send("user1", "Hello") == "Push to user1: Hello"


def test_sms_truncates_to_20():
    text = "x" * 25
    assert SmsNotifier().send("+380", text) == "SMS to +380: " + "x" * 20


def test_sms_boundary_20_and_21():
    assert SmsNotifier().send("n", "a" * 20).endswith("a" * 20)
    assert SmsNotifier().send("n", "a" * 21) == "SMS to n: " + "a" * 20


def test_sms_short_text_unchanged():
    assert SmsNotifier().send("n", "Hi") == "SMS to n: Hi"


def test_broadcast_order_and_content():
    result = broadcast([EmailNotifier(), SmsNotifier(), PushNotifier()], "bob", "y" * 30)
    assert result == ["Email to bob: " + "y" * 30, "SMS to bob: " + "y" * 20, "Push to bob: " + "y" * 30]


def test_broadcast_empty():
    assert broadcast([], "bob", "hi") == []


def test_broadcast_returns_one_message_per_notifier():
    assert len(broadcast([EmailNotifier()] * 3, "bob", "hi")) == 3


@pytest.mark.parametrize("cls", [EmailNotifier, SmsNotifier, PushNotifier])
def test_isinstance_notifier(cls):
    assert isinstance(cls(), Notifier)


def test_base_not_implemented():
    with pytest.raises(NotImplementedError):
        Notifier().send("a", "b")


@pytest.mark.parametrize("bad", ["", "  ", None, 5])
def test_invalid_recipient(bad):
    with pytest.raises(ValueError):
        EmailNotifier().send(bad, "hi")


@pytest.mark.parametrize("bad", ["", None, 5])
def test_invalid_text(bad):
    with pytest.raises(ValueError):
        PushNotifier().send("bob", bad)


def test_broadcast_propagates_invalid_data():
    with pytest.raises(ValueError):
        broadcast([EmailNotifier()], "", "hi")
