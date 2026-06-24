"""Command-line interface for the dyck-words package.

Two subcommands:

``list SEMILENGTH``
    Print every Dyck word of the given semilength, one per line, in
    lexicographic order.

``rank WORD``
    Print the lexicographic index of a single Dyck word.

``unrank INDEX SEMILENGTH``
    Print the Dyck word at a given index and semilength.
"""

from __future__ import annotations

import argparse
from collections.abc import Sequence

from dyck_words.words import dyck_rank, dyck_unrank, generate_dyck_words


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="dyck-words",
        description="List Dyck words of a given semilength or convert between word and rank.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    list_parser = subparsers.add_parser(
        "list",
        help="print all Dyck words of a given semilength in lexicographic order",
    )
    list_parser.add_argument("semilength", type=int, help="number of '(' (equivalently ')')")

    rank_parser = subparsers.add_parser(
        "rank",
        help="print the lexicographic index of a Dyck word",
    )
    rank_parser.add_argument("word", type=str, help="a Dyck word over '(' and ')'")

    unrank_parser = subparsers.add_parser(
        "unrank",
        help="print the Dyck word at a given index and semilength",
    )
    unrank_parser.add_argument("index", type=int, help="lexicographic index")
    unrank_parser.add_argument("semilength", type=int, help="number of '(' (equivalently ')')")

    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Run the CLI. Returns a process exit code."""
    parser = _build_parser()
    args = parser.parse_args(argv)
    if args.command == "list":
        for word in generate_dyck_words(semilength=args.semilength):
            print(word)
    elif args.command == "rank":
        print(dyck_rank(args.word))
    elif args.command == "unrank":
        print(dyck_unrank(index=args.index, semilength=args.semilength))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
