"""Dyck words, balanced parentheses, and the Catalan combinatorics around them.

A Dyck word of semilength ``n`` is a balanced-parenthesis string with ``n``
opening symbols ``"("`` and ``n`` closing symbols ``")"`` such that every prefix
holds at least as many ``"("`` as ``")"``. The same object is a Dyck path (a
non-negative lattice path of unit up/down steps from 0 back to 0) and a
non-crossing perfect matching of its positions. The number of Dyck words of
semilength ``n`` is the n-th Catalan number.

Example:
    >>> from dyck_words import catalan, generate_dyck_words, dyck_rank, dyck_unrank
    >>> catalan(3)
    5
    >>> generate_dyck_words(semilength=3)
    ['((()))', '(()())', '(())()', '()(())', '()()()']
    >>> dyck_rank("()()()")
    4
    >>> dyck_unrank(index=0, semilength=3)
    '((()))'
"""

from dyck_words.catalan import catalan
from dyck_words.paths import from_height_path, to_height_path, to_matching
from dyck_words.words import (
    dyck_rank,
    dyck_unrank,
    generate_dyck_words,
    is_dyck,
)

__all__ = [
    "catalan",
    "dyck_rank",
    "dyck_unrank",
    "from_height_path",
    "generate_dyck_words",
    "is_dyck",
    "to_height_path",
    "to_matching",
]
__version__ = "0.1.0"
