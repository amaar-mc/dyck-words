"""Dyck words: validation, generation, and lexicographic rank/unrank.

A **Dyck word** of semilength ``n`` is a string of ``n`` opening symbols ``"("``
and ``n`` closing symbols ``")"`` in which every prefix holds at least as many
``"("`` as ``")"``. Equivalently it is a balanced-parenthesis string. There are
``catalan(n)`` Dyck words of semilength ``n``.

The representation is fixed to the two characters ``"("`` and ``")"``. Ordering
treats ``"("`` as smaller than ``")"`` (its natural code-point order), so the
lexicographic order used throughout this module lists the most deeply nested
word first and the fully flat ``"()()..."`` word last.

All functions are pure and reject invalid input with a clear ValueError.
"""

from __future__ import annotations

from functools import cache

OPEN = "("
CLOSE = ")"


def is_dyck(word: str) -> bool:
    """Return whether ``word`` is a Dyck word over ``"("`` and ``")"``.

    A string qualifies when it contains only ``"("`` and ``")"``, has equal
    counts of each, and every prefix holds at least as many ``"("`` as ``")"``.
    The empty string is a Dyck word (the unique one of semilength 0).

    Parameters
    ----------
    word:
        Candidate string.

    Returns
    -------
    bool
        ``True`` if ``word`` is a balanced Dyck word, else ``False``.

    Examples
    --------
    >>> is_dyck("(())")
    True
    >>> is_dyck(")(")
    False
    >>> is_dyck("(()")
    False
    """
    height = 0
    for ch in word:
        if ch == OPEN:
            height += 1
        elif ch == CLOSE:
            height -= 1
            if height < 0:
                return False
        else:
            return False
    return height == 0


def _require_dyck(word: str) -> None:
    if not is_dyck(word):
        raise ValueError(f"expected a Dyck word over '(' and ')', got {word!r}")


@cache
def _suffix_count(opens_left: int, closes_left: int, height: int) -> int:
    """Count the valid Dyck completions from a partial state.

    Given that ``opens_left`` opens and ``closes_left`` closes remain to be
    placed and the running height (opens minus closes so far) is ``height``,
    return how many ways the suffix can be completed so the whole word is a
    Dyck word. This is the ballot / Catalan-triangle count that drives an
    enumerate-free rank and unrank.
    """
    if opens_left == 0 and closes_left == 0:
        return 1
    total = 0
    if opens_left > 0:
        total += _suffix_count(opens_left - 1, closes_left, height + 1)
    if closes_left > 0 and height > 0:
        total += _suffix_count(opens_left, closes_left - 1, height - 1)
    return total


def generate_dyck_words(*, semilength: int) -> list[str]:
    """Return all Dyck words of a given semilength in lexicographic order.

    Words are ordered with ``"("`` treated as smaller than ``")"``, so the list
    starts with the most deeply nested word ``"(((...)))"`` and ends with the
    flat word ``"()()...()"``. The list has exactly ``catalan(semilength)``
    entries, and its order is the one shared by :func:`dyck_rank` and
    :func:`dyck_unrank`.

    Parameters
    ----------
    semilength:
        Number of ``"("`` (equivalently of ``")"``). Must be >= 0.

    Returns
    -------
    list[str]
        Every Dyck word of the given semilength, lexicographically ascending.

    Raises
    ------
    ValueError
        If ``semilength`` is negative.

    Examples
    --------
    >>> generate_dyck_words(semilength=3)
    ['((()))', '(()())', '(())()', '()(())', '()()()']
    """
    if semilength < 0:
        raise ValueError(f"semilength must be >= 0, got {semilength}")
    words: list[str] = []
    prefix: list[str] = []

    def build(opens_left: int, closes_left: int, height: int) -> None:
        if opens_left == 0 and closes_left == 0:
            words.append("".join(prefix))
            return
        # "(" is lexicographically smaller, so emit that branch first.
        if opens_left > 0:
            prefix.append(OPEN)
            build(opens_left - 1, closes_left, height + 1)
            prefix.pop()
        if closes_left > 0 and height > 0:
            prefix.append(CLOSE)
            build(opens_left, closes_left - 1, height - 1)
            prefix.pop()

    build(semilength, semilength, 0)
    return words


def dyck_rank(word: str) -> int:
    """Return the lexicographic index of a Dyck word among its peers.

    The index counts, position by position, every Dyck word that is
    lexicographically smaller and shares the same semilength. It is the inverse
    of :func:`dyck_unrank` and matches the order of :func:`generate_dyck_words`,
    so ``generate_dyck_words(semilength=n)[dyck_rank(word)] == word``. The
    counting uses the ballot numbers directly, with no enumeration.

    Parameters
    ----------
    word:
        A Dyck word over ``"("`` and ``")"``.

    Returns
    -------
    int
        The position of ``word`` in ``0 .. catalan(semilength) - 1``.

    Raises
    ------
    ValueError
        If ``word`` is not a Dyck word.

    Examples
    --------
    >>> dyck_rank("()()()")
    4
    >>> dyck_rank("((()))")
    0
    """
    _require_dyck(word)
    n = len(word) // 2
    opens_left = n
    closes_left = n
    height = 0
    rank = 0
    for ch in word:
        if ch == OPEN:
            opens_left -= 1
            height += 1
        else:
            # Every word that places "(" at this position sorts earlier.
            if opens_left > 0:
                rank += _suffix_count(opens_left - 1, closes_left, height + 1)
            closes_left -= 1
            height -= 1
    return rank


def dyck_unrank(*, index: int, semilength: int) -> str:
    """Return the Dyck word at a given lexicographic index.

    The inverse of :func:`dyck_rank`: it walks the word left to right, at each
    step taking the ``"("`` branch when the index still falls inside its block
    of completions and otherwise the ``")"`` branch. The result equals
    ``generate_dyck_words(semilength=semilength)[index]`` without materializing
    the list.

    Parameters
    ----------
    index:
        Position in ``0 .. catalan(semilength) - 1``.
    semilength:
        Semilength of the word to produce. Must be >= 0.

    Returns
    -------
    str
        The Dyck word of the given semilength at lexicographic position
        ``index``.

    Raises
    ------
    ValueError
        If ``semilength`` is negative or ``index`` is out of range.

    Examples
    --------
    >>> dyck_unrank(index=0, semilength=3)
    '((()))'
    >>> dyck_unrank(index=4, semilength=3)
    '()()()'
    """
    if semilength < 0:
        raise ValueError(f"semilength must be >= 0, got {semilength}")
    total = _suffix_count(semilength, semilength, 0)
    if index < 0 or index >= total:
        raise ValueError(f"index must satisfy 0 <= index < {total}, got {index}")
    opens_left = semilength
    closes_left = semilength
    height = 0
    remaining = index
    out: list[str] = []
    for _ in range(2 * semilength):
        block = _suffix_count(opens_left - 1, closes_left, height + 1) if opens_left > 0 else 0
        if opens_left > 0 and remaining < block:
            out.append(OPEN)
            opens_left -= 1
            height += 1
        else:
            remaining -= block
            out.append(CLOSE)
            closes_left -= 1
            height -= 1
    return "".join(out)
