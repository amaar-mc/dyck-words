"""Generate Dyck words and verify the Catalan, path, and matching structure."""

from __future__ import annotations

from itertools import combinations

from dyck_words import (
    catalan,
    dyck_rank,
    dyck_unrank,
    generate_dyck_words,
    to_height_path,
    to_matching,
)


def _arcs_cross(a: tuple[int, int], b: tuple[int, int]) -> bool:
    (o1, c1), (o2, c2) = sorted((a, b))
    return o1 < o2 < c1 < c2


def show(semilength: int) -> None:
    words = generate_dyck_words(semilength=semilength)
    print(f"semilength={semilength}: {len(words)} Dyck words (catalan = {catalan(semilength)})")
    for index, word in enumerate(words):
        path = to_height_path(word)
        matching = to_matching(word)
        non_crossing = all(not _arcs_cross(a, b) for a, b in combinations(matching, 2))
        print(f"  {index}: {word}  heights={path}  matching={matching}")
        assert dyck_rank(word) == index
        assert dyck_unrank(index=index, semilength=semilength) == word
        assert path[0] == 0 and path[-1] == 0 and all(h >= 0 for h in path)
        assert non_crossing
    print()


def main() -> None:
    print("catalan(0..10):", [catalan(n) for n in range(11)])
    print()
    show(3)
    show(4)


if __name__ == "__main__":
    main()
