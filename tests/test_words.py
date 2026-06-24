"""Tests for Dyck word validation, generation, and rank/unrank.

Coverage:
- Golden generation order from the project requirements
- Lexicographic order and Catalan count of the generated lists
- is_dyck accepts every generated word and rejects malformed strings
- rank/unrank are an exact inverse pair matching the generation order
- Error handling for invalid inputs
"""

from __future__ import annotations

import pytest
from hypothesis import given
from hypothesis import strategies as st

from dyck_words import (
    catalan,
    dyck_rank,
    dyck_unrank,
    generate_dyck_words,
    is_dyck,
)

GOLDEN_SEMILENGTH_3 = ["((()))", "(()())", "(())()", "()(())", "()()()"]


# ---------------------------------------------------------------------------
# Golden generation
# ---------------------------------------------------------------------------


def test_golden_generate_semilength_3() -> None:
    assert generate_dyck_words(semilength=3) == GOLDEN_SEMILENGTH_3


def test_generate_semilength_0() -> None:
    assert generate_dyck_words(semilength=0) == [""]


def test_generate_semilength_1() -> None:
    assert generate_dyck_words(semilength=1) == ["()"]


def test_generate_semilength_2() -> None:
    assert generate_dyck_words(semilength=2) == ["(())", "()()"]


@pytest.mark.parametrize("n", range(0, 11))
def test_generate_count_is_catalan(n: int) -> None:
    assert len(generate_dyck_words(semilength=n)) == catalan(n)


@pytest.mark.parametrize("n", range(0, 9))
def test_generation_is_lexicographically_sorted(n: int) -> None:
    words = generate_dyck_words(semilength=n)
    assert words == sorted(words)
    assert len(set(words)) == len(words)


def test_negative_semilength_raises() -> None:
    with pytest.raises(ValueError, match="semilength must be >= 0"):
        generate_dyck_words(semilength=-1)


# ---------------------------------------------------------------------------
# is_dyck
# ---------------------------------------------------------------------------


@pytest.mark.parametrize("n", range(0, 9))
def test_is_dyck_accepts_all_generated(n: int) -> None:
    for word in generate_dyck_words(semilength=n):
        assert is_dyck(word)


@pytest.mark.parametrize("bad", [")(", "(()", "())(", "(", ")", "(()))", "((()"])
def test_is_dyck_rejects_unbalanced(bad: str) -> None:
    assert not is_dyck(bad)


@pytest.mark.parametrize("bad", ["[]", "(a)", "()x", "ab", "( )"])
def test_is_dyck_rejects_bad_symbols(bad: str) -> None:
    assert not is_dyck(bad)


def test_is_dyck_rejects_unequal_counts() -> None:
    assert not is_dyck("(()")
    assert not is_dyck("())")


# ---------------------------------------------------------------------------
# rank / unrank inverse pair
# ---------------------------------------------------------------------------


def test_golden_rank_semilength_3() -> None:
    for index, word in enumerate(GOLDEN_SEMILENGTH_3):
        assert dyck_rank(word) == index


def test_golden_unrank_semilength_3() -> None:
    for index, word in enumerate(GOLDEN_SEMILENGTH_3):
        assert dyck_unrank(index=index, semilength=3) == word


@pytest.mark.parametrize("n", range(0, 9))
def test_unrank_then_rank_is_identity(n: int) -> None:
    for index in range(catalan(n)):
        assert dyck_rank(dyck_unrank(index=index, semilength=n)) == index


@pytest.mark.parametrize("n", range(0, 9))
def test_rank_then_unrank_is_identity(n: int) -> None:
    for word in generate_dyck_words(semilength=n):
        assert dyck_unrank(index=dyck_rank(word), semilength=n) == word


@pytest.mark.parametrize("n", range(0, 9))
def test_unrank_indexes_generation(n: int) -> None:
    words = generate_dyck_words(semilength=n)
    for index, word in enumerate(words):
        assert dyck_unrank(index=index, semilength=n) == word


@pytest.mark.parametrize("n", range(0, 9))
def test_rank_is_generation_position(n: int) -> None:
    words = generate_dyck_words(semilength=n)
    for index, word in enumerate(words):
        assert dyck_rank(word) == index


@given(data=st.data())
def test_rank_unrank_property(data: st.DataObject) -> None:
    n = data.draw(st.integers(min_value=0, max_value=8))
    index = data.draw(st.integers(min_value=0, max_value=catalan(n) - 1))
    word = dyck_unrank(index=index, semilength=n)
    assert is_dyck(word)
    assert len(word) == 2 * n
    assert dyck_rank(word) == index


# ---------------------------------------------------------------------------
# Error handling
# ---------------------------------------------------------------------------


@pytest.mark.parametrize("bad", [")(", "(()", "abc", "(]"])
def test_rank_rejects_non_dyck(bad: str) -> None:
    with pytest.raises(ValueError, match="expected a Dyck word"):
        dyck_rank(bad)


def test_unrank_negative_semilength_raises() -> None:
    with pytest.raises(ValueError, match="semilength must be >= 0"):
        dyck_unrank(index=0, semilength=-1)


def test_unrank_index_too_large_raises() -> None:
    # catalan(3) == 5, so 5 is one past the end.
    with pytest.raises(ValueError, match="0 <= index < 5"):
        dyck_unrank(index=5, semilength=3)


def test_unrank_index_negative_raises() -> None:
    with pytest.raises(ValueError, match="0 <= index < 5"):
        dyck_unrank(index=-1, semilength=3)
