import pytest
from lab8.filesystem import File, Folder, Node


@pytest.fixture
def tree():
    root = Folder("root")
    root.add_file("a.txt", 10)
    docs = root.add_folder("docs")
    docs.add_file("b.txt", 20)
    sub = docs.add_folder("sub")
    sub.add_file("c.txt", 30)
    root.add_folder("empty")
    return root


def test_total_size(tree):
    assert tree.total_size() == 60


def test_count_files(tree):
    assert tree.count_files() == 3


def test_find_nested_file(tree):
    assert tree.find("c.txt") == "root/docs/sub/c.txt"


def test_find_top_level_file(tree):
    assert tree.find("a.txt") == "root/a.txt"


def test_find_folder_and_root(tree):
    assert tree.find("docs") == "root/docs"
    assert tree.find("root") == "root"


def test_find_missing_returns_none(tree):
    assert tree.find("nope.txt") is None


def test_find_returns_first_match_in_insertion_order():
    root = Folder("root")
    root.add_folder("a").add_file("x", 1)
    root.add_folder("b").add_file("x", 2)
    assert root.find("x") == "root/a/x"


def test_empty_folder_boundary():
    f = Folder("empty")
    assert f.total_size() == 0 and f.count_files() == 0 and f.find("x") is None


def test_zero_size_file_boundary():
    f = Folder("r")
    f.add_file("empty.bin", 0)
    assert f.total_size() == 0 and f.count_files() == 1


def test_subfolder_totals(tree):
    assert tree.folder("docs").total_size() == 50
    assert tree.folder("docs").count_files() == 2


def test_adding_to_subfolder_updates_parent_totals(tree):
    tree.folder("empty").add_file("new", 5)
    assert tree.total_size() == 65 and tree.count_files() == 4


def test_file_totals():
    f = File("f", 7)
    assert f.total_size() == 7 and f.count_files() == 1 and f.find("f") == "f"


def test_names_tuple(tree):
    assert tree.names() == ("a.txt", "docs", "empty")
    assert isinstance(tree.names(), tuple)


def test_folder_navigation_errors(tree):
    with pytest.raises(KeyError):
        tree.folder("missing")
    with pytest.raises(KeyError):
        tree.folder("a.txt")   # це файл


def test_duplicate_names_rejected(tree):
    with pytest.raises(ValueError):
        tree.add_file("a.txt", 1)
    with pytest.raises(ValueError):
        tree.add_folder("docs")


def test_file_is_read_only():
    with pytest.raises(AttributeError):
        File("f", 1).size = 100


def test_foreign_nodes_cannot_be_attached(tree):
    assert not hasattr(tree, "add") and not hasattr(tree, "add_node")


@pytest.mark.parametrize("bad", ["", "  ", "a/b", None, 5])
def test_invalid_names(bad):
    with pytest.raises(ValueError):
        Folder(bad)
    with pytest.raises(ValueError):
        File(bad, 1)
    with pytest.raises(ValueError):
        Folder("r").find(bad)


@pytest.mark.parametrize("bad", [-1, 1.5, "10", None, True])
def test_invalid_size(bad):
    with pytest.raises(ValueError):
        File("f", bad)


def test_base_node_find_not_implemented():
    with pytest.raises(NotImplementedError):
        Node("n").find("n")
