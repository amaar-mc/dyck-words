"""Tests for Dyck height paths and non-crossing matchings.

Coverage:
- Golden height paths and matchings
- to_height_path / from_height_path round-trip over all small Dyck words
- Height path invariants: starts and ends at 0, stays non-negative
- to_matching is a perfect, non-crossing matching
- Error handling for invalid inputs
"""

from __future__ import annotations

from itertools import combinations, pairwise

import pytest

from dyck_words import (
    from_height_path,
    generate_dyck_words,
    to_height_path,
    to_matching,
)


def _arcs_cross(a: tuple[int, int], b: tuple[int, int]) -> bool:
    (o1, c1), (o2, c2) = sorted((a, b))
    # Arcs cross when one opens inside the first and closes outside it.
    return o1 < o2 < c1 < c2


# ---------------------------------------------------------------------------
# Golden values
# ---------------------------------------------------------------------------


def test_golden_height_path_nested() -> None:
    assert to_height_path("(())") == [0, 1, 2, 1, 0]


def test_golden_height_path_flat() -> None:
    assert to_height_path("()()") == [0, 1, 0, 1, 0]


def test_golden_height_path_empty() -> None:
    assert to_height_path("") == [0]


def test_golden_matching_nested() -> None:
    assert to_matching("(())") == [(0, 3), (1, 2)]


def test_golden_matching_flat() -> None:
    assert to_matching("()()") == [(0, 1), (2, 3)]


def test_golden_from_height_path() -> None:
    assert from_height_path([0, 1, 2, 1, 0]) == "(())"


# ---------------------------------------------------------------------------
# Height path round-trip and invariants
# ---------------------------------------------------------------------------


@pytest.mark.parametrize("n", range(0, 8))
def test_height_path_round_trip(n: int) -> None:
    for word in generate_dyck_words(semilength=n):
        path = to_height_path(word)
        assert from_height_path(path) == word


@pytest.mark.parametrize("n", range(0, 8))
def test_height_path_invariants(n: int) -> None:
    for word in generate_dyck_words(semilength=n):
        path = to_height_path(word)
        assert len(path) == len(word) + 1
        assert path[0] == 0
        assert path[-1] == 0
        assert all(height >= 0 for height in path)
        for previous, current in pairwise(path):
            assert abs(current - previous) == 1


# ---------------------------------------------------------------------------
# Matching invariants
# ---------------------------------------------------------------------------


@pytest.mark.parametrize("n", range(0, 8))
def test_matching_is_perfect(n: int) -> None:
    for word in generate_dyck_words(semilength=n):
        pairs = to_matching(word)
        assert len(pairs) == n
        covered = sorted(index for pair in pairs for index in pair)
        assert covered == list(range(2 * n))
        for open_index, close_index in pairs:
            assert word[open_index] == "("
            assert word[close_index] == ")"
            assert open_index < close_index


@pytest.mark.parametrize("n", range(0, 8))
def test_matching_is_non_crossing(n: int) -> None:
    for word in generate_dyck_words(semilength=n):
        pairs = to_matching(word)
        for a, b in combinations(pairs, 2):
            assert not _arcs_cross(a, b)


# ---------------------------------------------------------------------------
# Error handling
# ---------------------------------------------------------------------------


@pytest.mark.parametrize("bad", [")(", "(()", "abc"])
def test_to_height_path_rejects_non_dyck(bad: str) -> None:
    with pytest.raises(ValueError, match="expected a Dyck word"):
        to_height_path(bad)


@pytest.mark.parametrize("bad", [")(", "(()", "abc"])
def test_to_matching_rejects_non_dyck(bad: str) -> None:
    with pytest.raises(ValueError, match="expected a Dyck word"):
        to_matching(bad)


def test_from_height_path_empty_raises() -> None:
    with pytest.raises(ValueError, match="non-empty"):
        from_height_path([])


def test_from_height_path_not_starting_at_zero_raises() -> None:
    with pytest.raises(ValueError, match="start and end at 0"):
        from_height_path([1, 2, 1, 0])


def test_from_height_path_not_ending_at_zero_raises() -> None:
    with pytest.raises(ValueError, match="start and end at 0"):
        from_height_path([0, 1, 2, 1])


def test_from_height_path_negative_raises() -> None:
    with pytest.raises(ValueError, match="non-negative"):
        from_height_path([0, -1, 0])


def test_from_height_path_bad_step_raises() -> None:
    with pytest.raises(ValueError, match=r"step must be \+1 or -1"):
        from_height_path([0, 2, 0])
