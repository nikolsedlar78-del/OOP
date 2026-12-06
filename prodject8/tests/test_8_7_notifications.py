import pytest
from lab8.notifications import Transport, SmtpTransport, FakeTransport, Notifier


def make_stub():
    created = []

    class StubSmtp:
        def __init__(self, host, port):
            self.host, self.port, self.messages = host, port, []
            created.append(self)

        def __enter__(self):
            return self

        def __exit__(self, *exc):
            return False

        def send_message(self, msg):
            self.messages.append(msg)

    return StubSmtp, created


def test_transport_cannot_be_instantiated():
    with pytest.raises(TypeError):
        Transport()


def test_notification_reaches_fake_transport():
    fake = FakeTransport()
    Notifier(fake).notify("ann@example.com", "Order shipped")
    assert fake.sent == (("ann@example.com", "Notification: Order shipped"),)


def test_fake_transport_starts_empty():
    assert FakeTransport().sent == ()


def test_messages_keep_order():
    fake = FakeTransport()
    n = Notifier(fake)
    n.notify("a", "one")
    n.notify("b", "two")
    assert [m for _, m in fake.sent] == ["Notification: one", "Notification: two"]


def test_transport_can_be_shared_between_notifiers():
    fake = FakeTransport()
    Notifier(fake).notify("a", "x")
    Notifier(fake).notify("b", "y")
    assert len(fake.sent) == 2


def test_sent_is_a_read_only_snapshot():
    fake = FakeTransport()
    Notifier(fake).notify("a", "x")
    snapshot = fake.sent
    assert isinstance(snapshot, tuple)
    Notifier(fake).notify("b", "y")
    assert len(snapshot) == 1


def test_smtp_transport_uses_injected_factory():
    stub_cls, created = make_stub()
    t = SmtpTransport("mail.local", 2525, smtp_factory=stub_cls)
    Notifier(t).notify("bob@example.com", "Hello")
    server = created[0]
    assert (server.host, server.port) == ("mail.local", 2525)
    msg = server.messages[0]
    assert msg["To"] == "bob@example.com" and msg["From"] == "noreply@example.com"
    assert msg.get_content().strip() == "Notification: Hello"


def test_notifier_works_with_any_transport():
    stub_cls, created = make_stub()
    for transport in (FakeTransport(), SmtpTransport("h", smtp_factory=stub_cls)):
        Notifier(transport).notify("a@b.c", "hi")
    assert len(created) == 1


@pytest.mark.parametrize("cls", [SmtpTransport, FakeTransport])
def test_isinstance_transport(cls):
    obj = SmtpTransport("h") if cls is SmtpTransport else cls()
    assert isinstance(obj, Transport)


@pytest.mark.parametrize("bad", [None, "smtp", object(), FakeTransport])
def test_notifier_requires_transport_instance(bad):
    with pytest.raises(TypeError):
        Notifier(bad)


def test_invalid_data_sends_nothing():
    fake = FakeTransport()
    n = Notifier(fake)
    with pytest.raises(ValueError):
        n.notify("", "text")
    with pytest.raises(ValueError):
        n.notify("a", "")
    with pytest.raises(ValueError):
        n.notify(None, "text")
    assert fake.sent == ()


@pytest.mark.parametrize("port", [0, 65536, -1, "25", None, True])
def test_invalid_smtp_port(port):
    with pytest.raises(ValueError):
        SmtpTransport("host", port)


def test_invalid_smtp_host():
    with pytest.raises(ValueError):
        SmtpTransport("")
