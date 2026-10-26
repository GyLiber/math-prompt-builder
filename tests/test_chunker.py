"""Long PDF paragraphs must respect the actual prompt budget."""

import pytest

from math_prompt_builder.chunker import chunk_text


def test_long_paragraph_is_split():
    source = " ".join(["alpha"] * 100)
    chunks = chunk_text(source, 45)
    assert len(chunks) > 1
    assert all(0 < len(chunk) <= 45 for chunk in chunks)
    assert " ".join(chunks).split() == source.split()


def test_unbroken_token_is_split():
    source = "x" * 200
    chunks = chunk_text(source, 33)
    assert all(len(chunk) <= 33 for chunk in chunks)
    assert "".join(chunks) == source


def test_short_paragraphs_remain_grouped():
    assert chunk_text("first\n\nsecond", 100) == ["first\n\nsecond"]


def test_invalid_limit():
    with pytest.raises(ValueError):
        chunk_text("test", 0)
