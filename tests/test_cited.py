"""Finding which entries a project cites."""

import os
import time
from pathlib import Path

import pytest
from sample import HOME

from agent_knowledge.cited import LARGEST, citations

REPOSITORY = "https://github.com/acme/facts"


@pytest.mark.parametrize(
    "link",
    [
        f"{HOME}/claims/herons.md",
        f"{REPOSITORY}/blob/0123abc/library/claims/herons.md#L4",
        f"{REPOSITORY}/raw/v1.0.0/library/claims/herons.md",
        f"[herons]({HOME}/claims/herons.md),",
        f"{HOME}/claims/%68erons.md",
        "HTTPS://GITHUB.COM/Acme/Facts/blob/main/library/claims/herons.md",
        f"{REPOSITORY}/blob/release/1.0/library/claims/herons.md",
        f"{REPOSITORY}/raw/refs/heads/main/library/claims/herons.md",
        f"{REPOSITORY}/blame/main/library/claims/herons.md",
        "https://raw.githubusercontent.com/acme/facts/main/library/claims/herons.md",
        "http://www.github.com/acme/facts/blob/main/library/claims/herons.md",
    ],
)
def test_a_link_to_an_entry_is_found(tmp_path: Path, link: str) -> None:
    (tmp_path / "notes.md").write_text(f"first line\nsee {link}\n")
    found, unread = citations(tmp_path, HOME)
    assert [(each.file, each.line, each.id) for each in found] == [("notes.md", 2, "/claims/herons")]
    assert not unread


@pytest.mark.parametrize(
    "link",
    [
        "https://github.com/acme/other/blob/main/library/claims/herons.md",
        f"{REPOSITORY}/blob/main/claims/herons.md",
        f"{HOME}/index.md",
        f"{HOME}/claims/index.md",
        "https://raw.githubusercontent.com/acme/other/main/library/claims/herons.md",
        "/claims/herons.md",
    ],
)
def test_any_other_link_is_not(tmp_path: Path, link: str) -> None:
    (tmp_path / "notes.md").write_text(link)
    assert citations(tmp_path, HOME) == ([], [])


def test_a_name_may_begin_like_the_list(tmp_path: Path) -> None:
    (tmp_path / "notes.md").write_text(f"{HOME}/claims/index-of-birds.md")
    assert [each.id for each in citations(tmp_path, HOME)[0]] == ["/claims/index-of-birds"]


def test_a_library_can_lie_at_the_top_of_a_repository_or_elsewhere(tmp_path: Path) -> None:
    for home in (f"{REPOSITORY}/blob/main", "https://git.acme.org/facts/-/blob/main/library"):
        (tmp_path / "notes.md").write_text(f"see {home}/claims/herons.md")
        assert [each.id for each in citations(tmp_path, home)[0]] == ["/claims/herons"]


def test_a_text_as_windows_writes_it_is_read(tmp_path: Path) -> None:
    (tmp_path / "notes.txt").write_text(f"see {HOME}/claims/herons.md", "utf-16")
    assert len(citations(tmp_path, HOME)[0]) == 1


def test_links_are_followed_only_where_nobody_else_looks(tmp_path: Path) -> None:
    project, shared = tmp_path / "project", tmp_path / "shared"
    for folder in (project, shared):
        folder.mkdir()
        (folder / "notes.md").write_text(f"{HOME}/claims/herons.md")
    (project / "again.md").symlink_to(project / "notes.md")
    (project / "other.md").symlink_to(shared / "notes.md")
    (project / "loop").symlink_to(project)
    (project / "docs").symlink_to(shared)
    (project / "gone.md").symlink_to(shared / "gone.md")
    (project / "itself").symlink_to(project / "itself")
    found, unread = citations(project, HOME)
    assert [each.file for each in found] == ["notes.md", "other.md"]
    assert unread == ["docs: leads out of the folder, so give it by itself"]


def test_a_link_ends_where_the_next_one_begins(tmp_path: Path) -> None:
    other = "https://github.com/acme/other/blob/main/library/claims/storks.md"
    readme = f"{REPOSITORY}/blob/main/README.md"
    for line in (f'{{"a":"{readme}","b":"{other}"}}', f"|{readme}|{other}|", f"{readme},{other}", f"{readme}{other}"):
        (tmp_path / "notes.md").write_text(line)
        assert citations(tmp_path, HOME) == ([], [])
    (tmp_path / "notes.md").write_text(f"{readme},{HOME}/claims/herons.md")
    assert [each.id for each in citations(tmp_path, HOME)[0]] == ["/claims/herons"]


def test_a_long_line_of_links_takes_no_long_time(tmp_path: Path) -> None:
    (tmp_path / "notes.md").write_text(f"{REPOSITORY}/blob/main/README.md/" * 20_000)  # 1 MB; it took minutes once
    begin = time.monotonic()
    assert citations(tmp_path, HOME) == ([], [])
    assert time.monotonic() - begin < 10


@pytest.mark.skipif(not hasattr(os, "mkfifo"), reason="there are no named pipes here")
def test_a_pipe_does_not_hold_it_up(tmp_path: Path) -> None:
    os.mkfifo(tmp_path / "pipe")
    assert citations(tmp_path, HOME) == ([], [])


def test_what_could_not_be_looked_at_is_said(tmp_path: Path) -> None:
    (tmp_path / "large.txt").write_bytes(b"x" * (LARGEST + 1))
    (tmp_path / "picture.png").write_bytes(b"\0" + HOME.encode())
    assert citations(tmp_path, HOME) == ([], ["large.txt: too large"])
    with pytest.raises(NotADirectoryError):
        citations(tmp_path / "gone", HOME)


def test_one_file_can_be_given_and_others_folders_are_passed_over(tmp_path: Path) -> None:
    (tmp_path / "node_modules").mkdir()
    for name in ("notes.md", "node_modules/notes.md"):
        (tmp_path / name).write_text(f"{HOME}/claims/herons.md")
    assert len(citations(tmp_path, HOME)[0]) == 1
    assert citations(tmp_path / "notes.md", HOME)[0][0].file == "notes.md"
