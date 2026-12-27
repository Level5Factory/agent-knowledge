"""The commands, with the difference between "no" and "could not look"."""

import errno
import io
import json
import os
import subprocess
import sys
from pathlib import Path

import pytest
from sample import HOME, library, text

from agent_knowledge.cited import LARGEST
from agent_knowledge.cli import main

AT = ["--at", "2030-02-01"]


@pytest.fixture
def root(tmp_path: Path) -> Path:
    storks = text(title="Storks do too", own_kind="inferred", own_rests_on=["/claims/herons.md"])
    return library(tmp_path / "library", {"/claims/herons": text(), "/claims/storks": storks})


def run(root: Path, command: str, *more: str) -> int:
    return main([command, "--library", str(root), *more])


def test_find_says_yes_no_or_could_not_look(root: Path, capsys: pytest.CaptureFixture[str]) -> None:
    assert run(root, "find", *AT, "herons") == 0
    assert "[/claims/herons]" in capsys.readouterr().out
    assert run(root, "find", *AT, "football") == 1
    (root / "claims/broken.md").write_text("no fields")
    assert run(root, "find", *AT, "football") == 2
    assert "/claims/broken.md" in capsys.readouterr().err
    assert run(root / "gone", "find", "herons") == 2


def test_find_answers_a_program(root: Path, capsys: pytest.CaptureFixture[str]) -> None:
    assert run(root, "find", *AT, "--json", "herons") == 0
    answer = json.loads(capsys.readouterr().out)
    assert answer["entries"][0]["address"] == f"{HOME}/claims/herons.md"
    assert set(answer) == {"entries", "left_out", "nearest", "not_covered", "problem"}


@pytest.mark.parametrize("id", ["/claims/herons", "claims/herons", "/claims/herons.md", "herons"])
def test_show_takes_an_id_as_it_is_seen(root: Path, capsys: pytest.CaptureFixture[str], id: str) -> None:
    assert run(root, "show", *AT, id) == 0
    out = capsys.readouterr().out
    assert "Look again on 2030-04-01" in out
    assert "What rests on it: /claims/storks" in out


def test_show_says_when_it_can_not_name_all_that_rests_on_it(root: Path, capsys: pytest.CaptureFixture[str]) -> None:
    (root / "claims/storks.md").write_text("no fields")
    assert run(root, "show", *AT, "herons") == 2
    said = capsys.readouterr()
    assert "[/claims/herons]" in said.out and "/claims/storks.md can't be read" in said.err


def test_show_says_when_there_is_none(root: Path) -> None:
    assert run(root, "show", "/claims/cranes") == 1
    (root / "claims/cranes.md").write_text("no fields")
    assert run(root, "show", "/claims/cranes") == 2


def test_due_names_first_what_most_rests_on_and_stops(root: Path, capsys: pytest.CaptureFixture[str]) -> None:
    assert run(root, "due", *AT) == 0
    assert capsys.readouterr().out == ""
    assert run(root, "due", *AT, "--within", "60", "--most", "1") == 1
    assert capsys.readouterr().out == "/claims/herons: due on 2030-04-01: Herons sleep on one leg\n1 more\n"
    assert run(root, "due", "--at", "2030-05-01") == 1
    assert "/claims/storks: due for another look; rests on /claims/herons" in capsys.readouterr().out


def test_due_names_five_unless_told_otherwise(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    root = library(tmp_path, {f"/claims/heron-{number}": text() for number in range(7)})
    assert run(root, "due", "--at", "2030-05-01") == 1
    lines = capsys.readouterr().out.splitlines()
    assert len(lines) == 6 and lines[-1] == "2 more"
    run(root, "due", "--at", "2030-05-01", "--most", "7")
    assert len(capsys.readouterr().out.splitlines()) == 7
    assert run(root, "due", "--at", "2030-03-31") == 0


def test_cited_can_not_look_without_the_address_of_the_library(tmp_path: Path) -> None:
    (tmp_path / "index.md").write_text('---\nokf_version: "0.3"\n---\n')
    assert run(tmp_path, "cited", *AT, str(tmp_path)) == 2


def test_due_names_only_what_somebody_can_do_something_about(root: Path, capsys: pytest.CaptureFixture[str]) -> None:
    guess = text(own_kind="assumed", own_wrong_if="one lies down")
    (root / "claims/guess.md").write_text(guess)
    assert run(root, "due", *AT) == 0
    (root / "claims/herons.md").write_text(text(stale_after="2030-03-01"))
    (root / "claims/storks.md").write_text(text(own_kind="inferred", own_rests_on=["/claims/herons.md"]))
    assert run(root, "due", "--at", "2030-02-20", "--within", "10") == 1
    assert capsys.readouterr().out == "/claims/herons: due on 2030-03-01: Herons sleep on one leg\n"
    (root / "claims/herons.md").write_text(text(status="deprecated"))
    assert run(root, "due", *AT) == 1
    assert capsys.readouterr().out.startswith("/claims/storks: rests on /claims/herons, which doesn't hold")


def test_cited_says_which_citations_fell(root: Path, tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    project = tmp_path / "project"
    project.mkdir()
    (project / "notes.md").write_text(f"{HOME}/claims/storks.md\n")
    assert run(root, "cited", *AT, str(project)) == 0
    assert capsys.readouterr().out == ""
    assert run(root, "cited", *AT, "--all", str(project)) == 0
    assert capsys.readouterr().out == f"{project / 'notes.md'}:1: /claims/storks: holds\n"
    assert run(root, "cited", *AT, "--all", str(project / "notes.md")) == 0
    assert capsys.readouterr().out == f"{project / 'notes.md'}:1: /claims/storks: holds\n"
    (root / "claims/herons.md").write_text(text(status="deprecated"), "utf-8")
    assert run(root, "cited", *AT, str(project)) == 1
    assert "rests on /claims/herons, which doesn't hold" in capsys.readouterr().out
    (project / "notes.md").write_text(f"{HOME}/claims/gone.md\n")
    assert run(root, "cited", *AT, str(project)) == 1
    assert "is not in the library" in capsys.readouterr().out
    assert run(root, "cited", *AT, str(project / "gone")) == 2


def test_cited_says_when_it_could_not_look_everywhere(
    root: Path, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    project = tmp_path / "project"
    project.mkdir()
    (project / "large").write_bytes(b"x" * (LARGEST + 1))
    assert run(root, "cited", *AT, str(project)) == 2
    assert "large: too large" in capsys.readouterr().err
    (project / "large").write_bytes(b"\0" + b"x" * LARGEST)
    assert run(root, "cited", *AT, str(project)) == 0
    (root / "claims/broken.md").write_text("no fields")
    assert run(root, "cited", *AT, str(project)) == 2
    assert "broken.md" in capsys.readouterr().err


def test_cited_tells_what_is_not_there_from_what_can_not_be_read(
    root: Path, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    (tmp_path / "notes.md").write_text(f"{HOME}/claims/storks.md\n")
    (root / "claims/storks.md").write_text("no fields")
    assert run(root, "cited", *AT, str(tmp_path / "notes.md")) == 2
    assert "/claims/storks: can't be read" in capsys.readouterr().out


def test_cited_knows_that_it_could_not_look_into_a_whole_folder(
    root: Path, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    (tmp_path / "notes.md").write_text(f"{HOME}/claims/herons.md")
    (root / "claims").rename(tmp_path / "elsewhere")
    (root / "claims").symlink_to(tmp_path / "elsewhere")
    assert run(root, "cited", *AT, str(tmp_path / "notes.md")) == 2
    assert "/claims/herons: can't be read" in capsys.readouterr().out


def test_a_fault_in_the_tool_is_no_answer(
    root: Path, capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr("agent_knowledge.cli.ask", lambda *_: 1 / 0)
    assert run(root, "find", "herons") == 2
    assert "ZeroDivisionError" in (said := capsys.readouterr().err) and "a fault in the tool" in said


def test_without_an_output_there_is_no_answer(root: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(sys, "stdout", None)
    assert run(root, "find", *AT, "herons") == 2


def test_due_can_look_as_far_as_there_are_days(root: Path) -> None:
    assert run(root, "due", "--at", "9999-12-31", "--within", "100000") == 1


def test_check_and_lists(root: Path, capsys: pytest.CaptureFixture[str]) -> None:
    assert run(root, "check") == 1
    assert "Nothing is wrong." not in capsys.readouterr().out
    assert run(root, "lists") == 0
    assert run(root, "check") == 0
    assert capsys.readouterr().out == "Nothing is wrong.\n"
    (root / "claims/broken.md").write_text("no fields")
    assert run(root, "lists") == 2
    assert run(root, "check") == 1


@pytest.mark.parametrize(
    "more", [["--at", "soon"], ["--budget", "-1"], ["--most", "-1"], ["--budget", "100001"], ["--most", "two"]]
)
def test_what_is_no_day_or_number_is_refused(root: Path, more: list[str]) -> None:
    with pytest.raises(SystemExit) as stopped:
        run(root, "find", *more, "herons")
    assert stopped.value.code == 2


def test_nothing_asked_is_not_nothing_found(root: Path, capsys: pytest.CaptureFixture[str]) -> None:
    assert run(root, "find", " ") == 2
    assert run(root, "find", *AT, "--tag", "birds", "herons") == 2
    assert "no entry has the tag birds; there are: herons" in capsys.readouterr().err
    assert run(root, "find", *AT, "--tag", "herons", "herons") == 0


def test_a_reader_that_stops_early_gets_no_traceback(root: Path) -> None:
    command = [sys.executable, "-m", "agent_knowledge", "find", "--library", str(root), *AT, "herons"]
    read, write = os.pipe()
    os.close(read)
    done = subprocess.run(command, stdout=write, stderr=subprocess.PIPE, text=True)
    os.close(write)
    assert (done.returncode, done.stderr) == (2, "")


@pytest.mark.parametrize("why", [errno.EPIPE, errno.EINVAL])  # on Linux, and on Windows
def test_a_closed_output_is_no_fault_of_a_file(
    root: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], why: int
) -> None:
    with (tmp_path / "out").open("w") as out:
        monkeypatch.setattr(sys, "stdout", Closed(out.fileno(), why))
        assert run(root, "find", *AT, "herons") == 2
    assert capsys.readouterr().err == ""


class Closed(io.StringIO):
    """An output that nobody reads any more."""

    def __init__(self, file: int, why: int) -> None:
        super().__init__()
        self.file, self.why = file, why

    def fileno(self) -> int:
        return self.file

    def flush(self) -> None:
        raise OSError(self.why, "as the system says it")


def test_a_log_takes_any_text_and_costs_no_answer(
    root: Path, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    log = tmp_path / "log.jsonl"
    assert run(root, "find", *AT, "--log", str(log), "herons sleep \ud83d") == 0
    assert json.loads(log.read_text("utf-8"))["question"] == "herons sleep \ud83d"
    capsys.readouterr()
    assert run(root, "find", *AT, "--log", str(tmp_path / "gone" / "log.jsonl"), "herons") == 2
    assert "[/claims/herons]" in capsys.readouterr().out


def test_a_log_keeps_what_was_asked_and_what_came_back(root: Path, tmp_path: Path) -> None:
    log = tmp_path / "log.jsonl"
    for question in ("herons", "football"):
        run(root, "find", *AT, "--log", str(log), question)
    lines = [json.loads(line) for line in log.read_text("utf-8").splitlines()]
    found = [("herons", ["/claims/herons", "/claims/storks"]), ("football", [])]
    assert [(line["question"], line["entries"]) for line in lines] == found
    assert lines[0]["at"] == "2030-02-01T00:00:00+00:00"
    assert lines[0]["tokens"] > lines[1]["tokens"]


def test_the_server_says_at_once_that_its_log_can_not_be_written(root: Path, tmp_path: Path) -> None:
    assert run(root, "mcp", "--log", str(tmp_path / "gone/log.jsonl")) == 2
