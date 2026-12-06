import pytest
from lab6.formatters import (TextFormatter, UpperFormatter, ReverseFormatter, TrimFormatter,
                             CensorFormatter, Pipeline)


def test_upper():
    assert UpperFormatter().format("abc") == "ABC"


def test_reverse_unicode():
    assert ReverseFormatter().format("привіт") == "тівирп"


def test_trim():
    assert TrimFormatter().format("  hi \n") == "hi"


def test_censor_basic_and_case_insensitive():
    c = CensorFormatter(["bad"])
    assert c.format("This is bad, BAD!") == "This is ***, ***!"


def test_censor_whole_words_only():
    assert CensorFormatter(["bad"]).format("badge") == "badge"


def test_censor_multiple_words():
    assert CensorFormatter(["foo", "quux"]).format("foo bar quux") == "*** bar ****"


def test_censor_empty_word_list_is_noop():
    assert CensorFormatter([]).format("anything") == "anything"


def test_empty_string_boundary():
    for f in (UpperFormatter(), ReverseFormatter(), TrimFormatter(), CensorFormatter(["x"])):
        assert f.format("") == ""


def test_pipeline_sequence():
    p = Pipeline([TrimFormatter(), UpperFormatter(), ReverseFormatter()])
    assert p.run("  abc ") == "CBA"


def test_pipeline_order_matters():
    a = Pipeline([ReverseFormatter(), CensorFormatter(["abc"])])
    b = Pipeline([CensorFormatter(["abc"]), ReverseFormatter()])
    assert a.run("cba") == "***"
    assert b.run("cba") == "abc"


def test_pipeline_empty_returns_input():
    assert Pipeline().run("same") == "same"
    assert len(Pipeline()) == 0


def test_pipeline_add_chain():
    p = Pipeline().add(UpperFormatter()).add(ReverseFormatter())
    assert len(p) == 2 and p.run("ab") == "BA"


@pytest.mark.parametrize("cls", [UpperFormatter, ReverseFormatter, TrimFormatter])
def test_isinstance_formatter(cls):
    assert isinstance(cls(), TextFormatter)


def test_base_not_implemented():
    with pytest.raises(NotImplementedError):
        TextFormatter().format("x")


@pytest.mark.parametrize("bad", [None, 5, ["a"]])
def test_non_string_input(bad):
    with pytest.raises(TypeError):
        UpperFormatter().format(bad)


def test_pipeline_rejects_non_formatter():
    with pytest.raises(TypeError):
        Pipeline(["upper"])


def test_censor_invalid_words():
    with pytest.raises(TypeError):
        CensorFormatter("bad")
    with pytest.raises(ValueError):
        CensorFormatter([""])
