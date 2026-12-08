import pytest

from task_11_4 import (CsvFormatter, FileSaver, LegacyReport, MemorySaver,
                       ReportData, TextFormatter, make_report)


def test_behavior_preserved_text():
    for nums in ([1, 2, 3, 4], [], [5]):
        old = LegacyReport("T", nums).to_text()
        assert TextFormatter().format(ReportData("T", nums)) == old


def test_behavior_preserved_file(tmp_path):
    p_old, p_new = tmp_path / "old.txt", tmp_path / "new.txt"
    LegacyReport("T", [1, 2]).save(p_old)
    make_report(ReportData("T", [1, 2]), TextFormatter(), FileSaver(), str(p_new))
    assert p_old.read_text(encoding="utf-8") == p_new.read_text(encoding="utf-8")


def test_stats_and_empty_boundary():
    d = ReportData("x", [1, 2, 3])
    assert d.sum() == 6 and d.avg() == 2
    e = ReportData("e")
    assert e.sum() == 0 and e.avg() == 0.0


def test_memory_saver_and_extension_csv():
    saver = MemorySaver()
    make_report(ReportData("T", [2, 4]), CsvFormatter(), saver, "r.csv")
    assert saver.files["r.csv"] == "title,sum,avg\nT,6,3.00"


def test_data_is_immutable():
    d = ReportData("x", [1])
    with pytest.raises(Exception):
        d.title = "y"
