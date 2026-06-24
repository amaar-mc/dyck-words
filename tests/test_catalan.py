"""Tests for Catalan numbers.

Coverage:
- Golden values from the project requirements
- Agreement with the binomial closed form
- The defining recurrence and the Dyck-word count
- Error handling for negative input
"""

from __future__ import annotations

from math import comb

import pytest

from dyck_words import catalan, generate_dyck_words

GOLDEN = [1, 1, 2, 5, 14, 42, 132, 429, 1430, 4862, 16796]


def test_golden_catalan_0_to_10() -> None:
    assert [catalan(n) for n in range(11)] == GOLDEN


@pytest.mark.parametrize("n", range(0, 60))
def test_matches_binomial_closed_form(n: int) -> None:
    assert catalan(n) == comb(2 * n, n) // (n + 1)


@pytest.mark.parametrize("n", range(0, 40))
def test_satisfies_recurrence(n: int) -> None:
    # C(n + 1) = sum_{i=0}^{n} C(i) * C(n - i)
    expected = sum(catalan(i) * catalan(n - i) for i in range(n + 1))
    assert catalan(n + 1) == expected


@pytest.mark.parametrize("n", range(0, 11))
def test_counts_dyck_words(n: int) -> None:
    assert len(generate_dyck_words(semilength=n)) == catalan(n)


def test_is_exact_big_integer() -> None:
    value = catalan(100)
    assert isinstance(value, int)
    assert value == comb(200, 100) // 101


@pytest.mark.parametrize("n", [-1, -5, -100])
def test_negative_raises(n: int) -> None:
    with pytest.raises(ValueError, match="n must be >= 0"):
        catalan(n)
