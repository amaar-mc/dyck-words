# dyck-words

[![CI](https://github.com/amaar-mc/dyck-words/actions/workflows/ci.yml/badge.svg)](https://github.com/amaar-mc/dyck-words/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](./LICENSE)

Dyck words, balanced parentheses, and the Catalan combinatorics around them in pure Python
with zero dependencies: validation, exact Catalan numbers, lexicographic generation, an
enumerate-free rank and unrank, lattice height paths, and non-crossing perfect matchings.

## What is this?

A **Dyck word** of semilength `n` is a string of `n` opening symbols `"("` and `n` closing
symbols `")"` in which every prefix holds at least as many `"("` as `")"`. These are exactly
the balanced-parenthesis strings: `"(())"` and `"()()"` qualify, while `")("` and `"(()"` do
not. The number of Dyck words of semilength `n` is the n-th **Catalan number**
`C(n) = binomial(2n, n) / (n + 1)`, the sequence `1, 1, 2, 5, 14, 42, 132, ...`.

The same object wears two other hats. Reading `"("` as a `+1` step and `")"` as a `-1` step
turns a Dyck word into a **Dyck path**: a lattice walk that starts at height 0, never drops
below 0, and returns to 0. And pairing each `"("` with the `")"` that closes it turns a Dyck
word into a **non-crossing perfect matching** of its `2n` positions, where the arcs never
cross. This library exposes all three views and the bijections between them.

The representation is fixed to the two characters `"("` and `")"`, with `"("` treated as
smaller than `")"`. That choice fixes one lexicographic order, used consistently by the
generator, the rank, and the unrank.

## Install

```sh
pip install dyck-words
```

## Quick start

```python
from dyck_words import (
    is_dyck, catalan,
    generate_dyck_words, dyck_rank, dyck_unrank,
    to_height_path, from_height_path, to_matching,
)

# Validate balanced parentheses
is_dyck("(())")   # True
is_dyck(")(")     # False
is_dyck("(()")    # False

# Catalan numbers, exact big integers
[catalan(n) for n in range(8)]   # [1, 1, 2, 5, 14, 42, 132, 429]

# All Dyck words of a semilength, in lexicographic order ("(" < ")")
generate_dyck_words(semilength=3)
# ['((()))', '(()())', '(())()', '()(())', '()()()']
len(generate_dyck_words(semilength=10)) == catalan(10)   # True

# Rank and unrank: the bijection with 0 .. catalan(n) - 1, same order, no enumeration
dyck_rank("((()))")                      # 0
dyck_rank("()()()")                      # 4
dyck_unrank(index=0, semilength=3)       # '((()))'
dyck_unrank(index=4, semilength=3)       # '()()()'

# Dyck path: +1 for "(", -1 for ")", a non-negative walk from 0 back to 0
to_height_path("(())")                   # [0, 1, 2, 1, 0]
from_height_path([0, 1, 2, 1, 0])        # '(())'

# Non-crossing perfect matching of the positions
to_matching("(())")                      # [(0, 3), (1, 2)]
to_matching("()()")                      # [(0, 1), (2, 3)]
```

## Command line

The package installs a `dyck-words` command:

```sh
dyck-words list 3            # all Dyck words of semilength 3, one per line
dyck-words rank "()()()"     # 4
dyck-words unrank 0 3        # ((()))
```

## API

Functions with more than one parameter are keyword-only and have no defaults. Words are plain
`str` over `"("` and `")"`.

| Function | Description |
|---|---|
| `is_dyck(word)` | Whether `word` is a balanced Dyck word |
| `catalan(n)` | The n-th Catalan number, exact integer |
| `generate_dyck_words(*, semilength)` | All Dyck words of `semilength`, lexicographically ascending |
| `dyck_rank(word)` | Lexicographic index of `word` among words of its semilength |
| `dyck_unrank(*, index, semilength)` | The Dyck word at a given index and semilength |
| `to_height_path(word)` | The `len(word) + 1` lattice heights, starting at 0 |
| `from_height_path(path)` | The Dyck word reconstructed from a height path |
| `to_matching(word)` | The non-crossing perfect matching of positions |

Inputs are validated: a negative `n` or `semilength`, a non-Dyck word passed to `dyck_rank`,
an `index` out of range in `dyck_unrank`, bad symbols, or a malformed height path all raise a
clear `ValueError`.

## Definitions

**Dyck word.** A string over `"("` and `")"` with equal counts of each such that no prefix
has more `")"` than `"("`. The empty string is the unique Dyck word of semilength 0.

**Catalan number.** `C(n) = binomial(2n, n) / (n + 1)`. Here it is computed with integer
arithmetic via the product `C(n) = prod_{k=1}^{n} (n + k) / k`, exact for arbitrarily large
`n`. It counts the Dyck words of semilength `n`, among hundreds of other families.

**Lexicographic order.** With `"("` ordered before `")"`, the smallest word of semilength `n`
is the fully nested `"((...))"` and the largest is the flat `"()()...()"`. This single order
is shared by `generate_dyck_words`, `dyck_rank`, and `dyck_unrank`.

**Rank and unrank.** `dyck_rank` maps a Dyck word to its position in that order and
`dyck_unrank` maps a position back to its word; they are an exact inverse pair. Both run on
the **ballot numbers** (the Catalan triangle): at each position, the count of completions that
would place `"("` here forms a contiguous block, so the index can be read or written one
symbol at a time without ever materializing the list.

**Height path.** Mapping `"("` to `+1` and `")"` to `-1` and taking running sums yields a
lattice path with `2n + 1` heights that begins and ends at 0 and stays non-negative. This is
the Dyck path picture, and `from_height_path` inverts it.

**Non-crossing matching.** A stack scan pairs each `"("` with the `")"` that closes it. The
resulting `n` arcs form a perfect matching of the `2n` positions in which any two arcs are
nested or disjoint but never crossing.

## References

- Stanley, R. P. (2015). Catalan Numbers. Cambridge University Press.
- Knuth, D. E. (2011). The Art of Computer Programming, Volume 4A: Combinatorial Algorithms, Part 1. Section 7.2.1.6.
- Dyck, W. (1882). Gruppentheoretische Studien. Mathematische Annalen.
- OEIS Foundation. Sequence A000108 (Catalan numbers).

## License

MIT. Copyright (c) 2026 Amaar Chughtai.
