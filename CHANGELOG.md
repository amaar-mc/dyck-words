# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project
adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2026-06-23

### Added
- `is_dyck(word)`: validate that a string over `"("` and `")"` is a balanced
  Dyck word, with every prefix holding at least as many `"("` as `")"`.
- `catalan(n)`: the n-th Catalan number as an exact big integer, computed with
  integer arithmetic via the product formula.
- `generate_dyck_words(*, semilength)`: all Dyck words of a given semilength in
  lexicographic order (`"("` before `")"`), `catalan(semilength)` of them.
- `dyck_rank(word)` and `dyck_unrank(*, index, semilength)`: the inverse pair
  between Dyck words and `0 .. catalan(n) - 1`, in the same order as
  `generate_dyck_words`, counted with ballot numbers and no enumeration.
- `to_height_path(word)` and `from_height_path(path)`: the bijection between a
  Dyck word and its non-negative lattice path of `+1` / `-1` steps from 0 to 0.
- `to_matching(word)`: the non-crossing perfect matching of a Dyck word's
  positions, pairing each `"("` with the `")"` that closes it.
- `dyck-words` command-line interface with `list`, `rank`, and `unrank`
  subcommands.
