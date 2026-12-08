import pytest

from task_11_7 import (FaxSender, LegacyOldPrinter, MultiFunction, OldPrinter,
                       Printer, Scanner, run_print_job)


def test_behavior_preserved():
    assert OldPrinter().print("a") == LegacyOldPrinter().print("a") == "print:a"


def test_both_devices_work_with_print_job():
    assert run_print_job(OldPrinter(), "doc") == "print:doc"
    assert run_print_job(MultiFunction(), "doc") == "print:doc"


def test_old_printer_has_no_fake_methods():
    p = OldPrinter()
    assert not hasattr(p, "scan") and not hasattr(p, "fax")
    assert not isinstance(p, (Scanner, FaxSender))
    with pytest.raises(NotImplementedError):
        LegacyOldPrinter().scan()      # проблема старого дизайну


def test_multifunction_full():
    m = MultiFunction()
    assert m.scan() == "scanned" and m.fax("d", "123") == "fax:d->123"


def test_print_job_rejects_non_printer_and_empty():
    class OnlyScanner(Scanner):
        def scan(self):
            return "x"

    with pytest.raises(TypeError):
        run_print_job(OnlyScanner(), "doc")
    with pytest.raises(ValueError):
        run_print_job(OldPrinter(), "")


def test_custom_printer_extension():
    class Pdf(Printer):
        def print(self, doc):
            return f"pdf:{doc}"

    assert run_print_job(Pdf(), "x") == "pdf:x"
