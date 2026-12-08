import pytest

from task_10_8 import Priority, Status, Task, by_status, next_task


def test_advance_cycle():
    t = Task("a", Priority.LOW)
    assert t.status is Status.TODO
    t.advance()
    assert t.status is Status.DOING
    t.advance()
    assert t.status is Status.DONE


def test_advance_done_raises():
    t = Task("a", Priority.LOW, Status.DONE)
    with pytest.raises(ValueError):
        t.advance()


def test_by_status():
    ts = [Task("a", Priority.LOW), Task("b", Priority.HIGH, Status.DONE),
          Task("c", Priority.MEDIUM)]
    assert [t.title for t in by_status(ts, Status.TODO)] == ["a", "c"]
    assert by_status(ts, Status.DOING) == []
    assert by_status([], Status.TODO) == []


def test_next_task():
    ts = [Task("low", Priority.LOW), Task("done", Priority.HIGH, Status.DONE),
          Task("mid", Priority.MEDIUM, Status.DOING), Task("mid2", Priority.MEDIUM)]
    assert next_task(ts).title == "mid"


def test_next_task_none():
    assert next_task([]) is None
    assert next_task([Task("x", Priority.HIGH, Status.DONE)]) is None


def test_intenum_comparison():
    assert Priority.HIGH > Priority.LOW and Priority.MEDIUM == 2
