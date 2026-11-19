import pytest

from sandbox.text import slugify, truncate, word_count


@pytest.mark.parametrize(
    ("title", "slug"),
    [
        ("Hello World", "hello-world"),
        ("  trailing spaces  ", "trailing-spaces"),
        ("Pytest: fixtures & more!", "pytest-fixtures-more"),
        ("already-a-slug", "already-a-slug"),
        ("Don't split apostrophes", "don't-split-apostrophes"),
        ("", ""),
    ],
    ids=["simple", "whitespace", "punctuation", "existing", "apostrophe", "empty"],
)
def test_slugify(title, slug):
    assert slugify(title) == slug


def test_word_count():
    assert word_count("one two three") == 3
    assert word_count("") == 0


def test_truncate_short_text_unchanged():
    assert truncate("abc", 10) == "abc"


def test_truncate_long_text():
    assert truncate("abcdefghij", 6) == "abc..."


@pytest.mark.xfail(reason="no suffix when limit <= len(suffix)", strict=True)
def test_truncate_limit_below_suffix():
    assert truncate("abcdef", 2) == ".."


def test_truncate_negative_limit():
    with pytest.raises(ValueError):
        truncate("abc", -1)