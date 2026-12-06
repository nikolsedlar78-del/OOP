import pytest
from lab6.documents import (Document, PlainText, Markdown, Html, Heading, Paragraph, BulletList)


@pytest.fixture
def elements():
    return [Heading("Title", 1), Paragraph("Hello world"), BulletList(["a", "b"])]


def test_plain_text(elements):
    assert PlainText().render(elements) == "TITLE\n=====\n\nHello world\n\n* a\n* b"


def test_markdown(elements):
    assert Markdown().render(elements) == "# Title\n\nHello world\n\n- a\n- b"


def test_html(elements):
    assert Html().render(elements) == "<h1>Title</h1>\n<p>Hello world</p>\n<ul><li>a</li><li>b</li></ul>"


def test_same_elements_different_formats(elements):
    outputs = {type(d).__name__: d.render(elements) for d in (PlainText(), Markdown(), Html())}
    assert len(set(outputs.values())) == 3


def test_heading_levels():
    assert PlainText().render([Heading("Sub", 2)]) == "Sub\n---"
    assert PlainText().render([Heading("Sub", 3)]) == "Sub"
    assert Markdown().render([Heading("Sub", 3)]) == "### Sub"
    assert Html().render([Heading("Sub", 6)]) == "<h6>Sub</h6>"


def test_html_escapes():
    assert Html().render([Paragraph("a < b & c")]) == "<p>a &lt; b &amp; c</p>"


def test_empty_document():
    for d in (PlainText(), Markdown(), Html()):
        assert d.render([]) == ""


def test_single_item_list():
    assert Markdown().render([BulletList(["only"])]) == "- only"


def test_render_accepts_generator():
    assert Markdown().render(Paragraph(t) for t in ["x", "y"]) == "x\n\ny"


@pytest.mark.parametrize("cls", [PlainText, Markdown, Html])
def test_isinstance_document(cls):
    assert isinstance(cls(), Document)


def test_base_not_implemented():
    with pytest.raises(NotImplementedError):
        Document().render([Paragraph("x")])


def test_render_rejects_non_elements():
    with pytest.raises(TypeError):
        Markdown().render(["plain string"])


@pytest.mark.parametrize("level", [0, 7, "1", 1.5, None])
def test_invalid_heading_level(level):
    with pytest.raises(ValueError):
        Heading("T", level)


def test_invalid_texts_and_lists():
    with pytest.raises(ValueError):
        Heading("", 1)
    with pytest.raises(ValueError):
        Paragraph("   ")
    with pytest.raises(ValueError):
        BulletList([])
    with pytest.raises(ValueError):
        BulletList([""])
    with pytest.raises(TypeError):
        BulletList("abc")
