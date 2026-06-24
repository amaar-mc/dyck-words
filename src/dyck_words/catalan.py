"""Catalan numbers.

The n-th Catalan number ``C(n) = binomial(2n, n) / (n + 1)`` counts, among many
other things, the Dyck words of semilength ``n``. The values grow quickly, so
they are computed exactly with Python big integers and never via floating point.

The sequence begins ``1, 1, 2, 5, 14, 42, 132, 429, 1430, 4862, 16796, ...``.
"""

from __future__ import annotations


def catalan(n: int) -> int:
    """Return the n-th Catalan number as an exact integer.

    The product formula ``C(n) = prod_{k=1}^{n} (n + k) / k`` is evaluated with
    integer arithmetic only, so the result is exact for arbitrarily large ``n``.

    Parameters
    ----------
    n:
        Index into the Catalan sequence. Must be >= 0.

    Returns
    -------
    int
        The n-th Catalan number ``binomial(2n, n) / (n + 1)``.

    Raises
    ------
    ValueError
        If ``n`` is negative.

    Examples
    --------
    >>> [catalan(n) for n in range(8)]
    [1, 1, 2, 5, 14, 42, 132, 429]
    """
    if n < 0:
        raise ValueError(f"n must be >= 0, got {n}")
    result = 1
    # C(n) = product over k of (n + k) / k for k in 1..n; each partial product
    # is an integer because it equals binomial(n + k, k).
    for k in range(1, n + 1):
        result = result * (n + k) // k
    return result // (n + 1)
