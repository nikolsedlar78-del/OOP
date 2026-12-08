import pytest
from task_9_5 import Database, Transaction


def test_commit_on_success():
    db = Database({"a": 1})
    with Transaction(db):
        db.data["b"] = 2
        db.data["a"] = 10
    assert db.data == {"a": 10, "b": 2}


def test_rollback_on_error_and_exception_propagates():
    db = Database({"a": 1, "lst": [1]})
    with pytest.raises(RuntimeError):
        with Transaction(db):
            db.data["a"] = 99
            db.data["lst"].append(2)
            del db.data["lst"]
            db.data["new"] = 1
            raise RuntimeError("boom")
    assert db.data == {"a": 1, "lst": [1]}


def test_empty_db_rollback():
    db = Database()
    with pytest.raises(ValueError):
        with Transaction(db):
            db.data["x"] = 1
            raise ValueError
    assert db.data == {}


def test_reference_to_data_preserved():
    db = Database({"a": 1})
    ref = db.data
    with pytest.raises(KeyError):
        with Transaction(db):
            db.data["a"] = 2
            raise KeyError("k")
    assert db.data is ref and ref == {"a": 1}
