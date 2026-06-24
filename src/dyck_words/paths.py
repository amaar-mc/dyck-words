"""Classic Dyck word bijections: lattice height paths and non-crossing matchings.

A Dyck word is the same object as a **Dyck path**: read ``"("`` as a step ``+1``
(up) and ``")"`` as a step ``-1`` (down). The running partial sums form a lattice
path that starts at 0, never drops below 0, and returns to 0. The word is also a
**non-crossing perfect matching** of its positions: each ``"("`` pairs with the
``")"`` that closes it, and the resulting arcs never cross.

All functions are pure and reject invalid input with a clear ValueError.
"""

from __future__ import annotations

from itertools import pairwise

from dyck_words.words import CLOSE, OPEN, is_dyck


def _require_dyck(word: str) -> None:
    if not is_dyck(word):
        raise ValueError(f"expected a Dyck word over '(' and ')', got {word!r}")


def to_height_path(word: str) -> list[int]:
    """Return the lattice heights of a Dyck word, including the start at 0.

    Each ``"("`` is a ``+1`` step and each ``")"`` a ``-1`` step; the result is
    the list of running partial sums. For a Dyck word of semilength ``n`` the
    path has ``2n + 1`` entries, starts and ends at 0, and is never negative.

    Parameters
    ----------
    word:
        A Dyck word over ``"("`` and ``")"``.

    Returns
    -------
    list[int]
        The heights ``[0, h_1, h_2, ..., 0]`` of length ``len(word) + 1``.

    Raises
    ------
    ValueError
        If ``word`` is not a Dyck word.

    Examples
    --------
    >>> to_height_path("(())")
    [0, 1, 2, 1, 0]
    >>> to_height_path("()()")
    [0, 1, 0, 1, 0]
    """
    _require_dyck(word)
    heights = [0]
    height = 0
    for ch in word:
        height += 1 if ch == OPEN else -1
        heights.append(height)
    return heights


def from_height_path(path: list[int]) -> str:
    """Return the Dyck word whose height profile is ``path``.

    The inverse of :func:`to_height_path`: consecutive heights must differ by
    exactly ``+1`` (an opening ``"("``) or ``-1`` (a closing ``")"``). The path
    must start and end at 0 and stay non-negative, which is exactly the
    condition for the recovered word to be a Dyck word.

    Parameters
    ----------
    path:
        A non-negative lattice path beginning and ending at 0 with unit steps.

    Returns
    -------
    str
        The Dyck word reconstructed from the steps of ``path``.

    Raises
    ------
    ValueError
        If ``path`` is empty, does not start and end at 0, dips below 0, or has
        a step that is not ``+1`` or ``-1``.

    Examples
    --------
    >>> from_height_path([0, 1, 2, 1, 0])
    '(())'
    """
    if not path:
        raise ValueError("path must be non-empty, got an empty list")
    if path[0] != 0 or path[-1] != 0:
        raise ValueError(f"path must start and end at 0, got {path[0]} and {path[-1]}")
    chars: list[str] = []
    for previous, current in pairwise(path):
        if current < 0:
            raise ValueError(f"path must stay non-negative, got height {current}")
        step = current - previous
        if step == 1:
            chars.append(OPEN)
        elif step == -1:
            chars.append(CLOSE)
        else:
            raise ValueError(f"each step must be +1 or -1, got step {step}")
    return "".join(chars)


def to_matching(word: str) -> list[tuple[int, int]]:
    """Return the non-crossing perfect matching of a Dyck word's positions.

    Each ``"("`` is paired with the ``")"`` that closes it, found by a stack
    scan. The pairs ``(open_index, close_index)`` are returned sorted by their
    opening position. The matching is perfect (every position appears once) and
    non-crossing (for any two arcs they are either nested or disjoint).

    Parameters
    ----------
    word:
        A Dyck word over ``"("`` and ``")"``.

    Returns
    -------
    list[tuple[int, int]]
        The ``len(word) // 2`` matched index pairs, sorted by opening index.

    Raises
    ------
    ValueError
        If ``word`` is not a Dyck word.

    Examples
    --------
    >>> to_matching("(())")
    [(0, 3), (1, 2)]
    >>> to_matching("()()")
    [(0, 1), (2, 3)]
    """
    _require_dyck(word)
    stack: list[int] = []
    pairs: list[tuple[int, int]] = []
    for index, ch in enumerate(word):
        if ch == OPEN:
            stack.append(index)
        else:
            pairs.append((stack.pop(), index))
    pairs.sort()
    return pairs
