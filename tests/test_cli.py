"""Tests for the dyck-words command-line interface."""

from __future__ import annotations

import pytest

from dyck_words.__main__ import main


def test_cli_list(capsys: pytest.CaptureFixture[str]) -> None:
    exit_code = main(["list", "3"])
    assert exit_code == 0
    out = capsys.readouterr().out
    assert out.splitlines() == ["((()))", "(()())", "(())()", "()(())", "()()()"]


def test_cli_list_semilength_0(capsys: pytest.CaptureFixture[str]) -> None:
    exit_code = main(["list", "0"])
    assert exit_code == 0
    out = capsys.readouterr().out
    assert out.splitlines() == [""]


def test_cli_rank(capsys: pytest.CaptureFixture[str]) -> None:
    exit_code = main(["rank", "()()()"])
    assert exit_code == 0
    assert capsys.readouterr().out.strip() == "4"


def test_cli_unrank(capsys: pytest.CaptureFixture[str]) -> None:
    exit_code = main(["unrank", "0", "3"])
    assert exit_code == 0
    assert capsys.readouterr().out.strip() == "((()))"


def test_cli_rank_unrank_round_trip(capsys: pytest.CaptureFixture[str]) -> None:
    main(["unrank", "2", "4"])
    word = capsys.readouterr().out.strip()
    main(["rank", word])
    assert capsys.readouterr().out.strip() == "2"


def test_cli_list_bad_semilength_raises() -> None:
    with pytest.raises(ValueError, match="semilength must be >= 0"):
        main(["list", "-1"])


def test_cli_rank_bad_word_raises() -> None:
    with pytest.raises(ValueError, match="expected a Dyck word"):
        main(["rank", ")("])
