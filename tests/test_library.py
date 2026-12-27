"""A library in a folder: what is wrong with it is named, and what can't be read is never left out in silence."""

import os
from pathlib import Path
from typing import Any

import pytest
from sample import HOME, library, text

from agent_knowledge import okf
from agent_knowledge.entry import OWN
from agent_knowledge.library import NoLibrary, lists, load, problems, write_lists


def written(root: Path, entries: dict[str, str]) -> Path:
    """A library whose lists are up to date."""
    write_lists(library(root, entries), load(root))
    return root


def test_a_sound_library_has_no_problem(tmp_path: Path) -> None:
    storks = text(own_kind="inferred", own_rests_on=["/claims/herons.md"], own_against="/claims/cranes.md")
    root = written(tmp_path, {"/claims/herons": text(), "/claims/storks": storks, "/claims/cranes": text()})
    assert problems(root) == []
    assert set(load(root).entries) == {"/claims/herons", "/claims/storks", "/claims/cranes"}


def test_an_entry_in_use_needs_a_check_of_what_it_says_now(tmp_path: Path) -> None:
    changed: dict[str, Any] = {"generated": {"by": "process:first-reader", "at": "2030-01-02T10:00:01Z"}}
    (found,) = problems(written(tmp_path / "1", {"/claims/herons": text(**changed)}))
    assert "nobody has confirmed it since it last changed" in found
    opinion = text(own_kind="opinion", verified=None)
    assert (
        problems(written(tmp_path / "2", {"/claims/herons": text(**changed, status="draft"), "/claims/a": opinion}))
        == []
    )


@pytest.mark.parametrize(
    ("changes", "why"),
    [
        ({"own_rests_on": ["/claims/storks.md"]}, "rests-on leads to /claims/storks.md, which is not there"),
        ({"own_against": ["/claims/storks.md"]}, "against leads to /claims/storks.md, which is not there"),
        ({"status": "deprecated", "superseded_by": "/claims/storks.md"}, "superseded_by leads to /claims/storks.md"),
    ],
)
def test_a_link_to_nothing_is_a_problem(tmp_path: Path, changes: dict[str, str], why: str) -> None:
    (found,) = problems(written(tmp_path, {"/claims/herons": text(**changes)}))
    assert why in found


@pytest.mark.parametrize(
    "link", ["/claims/storks.md", "claims/storks.md", "gone.md", "gone.md#top", "<gone.md>", " gone.md", "x" * 300]
)
def test_a_link_in_the_text_has_to_lead_somewhere_on_the_web_too(tmp_path: Path, link: str) -> None:
    entries = {"/claims/herons": text(f"See [here]({link}).[^atlas]"), "/claims/storks": text()}
    (found,) = problems(written(tmp_path, entries))
    assert f"its text links to {link.strip(' <>')}, which leads nowhere" in found


def test_a_link_to_a_label_has_to_lead_somewhere_too(tmp_path: Path) -> None:
    (found,) = problems(written(tmp_path, {"/claims/herons": text("As [here][s].[^atlas]\n\n[s]: gone.md")}))
    assert "its text links to gone.md" in found
    (found,) = problems(written(tmp_path, {"/claims/herons": text("As [here](%ff.md).[^atlas]")}))
    assert "is not in UTF-8" in found


@pytest.mark.parametrize(
    "words",
    [
        "[a](storks.md), [b](../claims/storks.md#x), [c](HTTPS://acme.org), [d](mailto:a@acme.org) and [e](#x)",
        "[a](<../claims/storks.md>) and [b](%73torks.md) and [c [d]](storks.md)",
        "`handlers[name](event)` and [s]\n\n[s]: storks.md\n\nEnd",
        "They do.[^atlas](Table 4)",
    ],
)
def test_what_leads_somewhere_or_is_no_link_is_no_problem(tmp_path: Path, words: str) -> None:
    entries = {"/claims/herons": text(f"{words}.[^atlas]"), "/claims/storks": text()}
    assert problems(written(tmp_path, entries)) == []


def test_a_circle_is_a_problem(tmp_path: Path) -> None:
    herons, storks = (text(own_rests_on=[f"/claims/{name}.md"]) for name in ("storks", "herons"))
    found = problems(written(tmp_path, {"/claims/herons": herons, "/claims/storks": storks}))
    assert len(found) == 2 and all("rests on itself" in each for each in found)


@pytest.mark.parametrize("ref", ["main", "v1.0.0", "0123abc"])
def test_a_library_is_no_source_of_itself(tmp_path: Path, ref: str) -> None:
    address = f"{HOME.replace('/main/', f'/{ref}/')}/claims/storks.md"
    source = {"id": "atlas", "resource": address, f"{OWN}where": "All of it", f"{OWN}read": "2030-01-01"}
    (found,) = problems(written(tmp_path, {"/claims/herons": text(sources=[source])}))
    assert "its source is an entry of this library" in found


def test_a_list_that_is_out_of_date_is_a_problem(tmp_path: Path) -> None:
    root = written(tmp_path, {"/claims/herons": text()})
    (root / "claims/herons.md").write_text(text(title="Herons sleep on both legs"), "utf-8")
    old = [f"claims/index.md: the list is out of date, so run: agent-knowledge lists --library {root}"]
    assert problems(root) == old
    (root / "claims/index.md").write_bytes(b"caf\xe9")
    assert problems(root) == old
    (root / "claims/herons.md").unlink()
    assert problems(root) == old  # because it leads to an entry that is gone
    write_lists(root, load(root))
    assert problems(root) == [] and not (root / "claims/index.md").exists()


def test_what_can_not_be_read_is_named(tmp_path: Path) -> None:
    root = library(tmp_path, {"/claims/herons": text(), "/claims/deep/storks": text(), "/reviews/cranes": "no fields"})
    (root / "claims/note.txt").write_text("I am no entry.")
    (root / "claims/link.md").symlink_to(root / "claims/herons.md")
    (root / "claims/folder").symlink_to(root / "reviews")
    (root / "claims/bytes.md").write_bytes(b"\xff\xfe")
    (root / "claims/bare").write_text(text())
    found = load(root)
    assert list(found.entries) == ["/claims/herons"]
    assert set(found.unread) == {
        "/claims/bare",
        "/claims/bytes.md",
        "/claims/deep/storks.md",
        "/claims/folder",
        "/claims/link.md",
        "/claims/note.txt",
        "/reviews/cranes.md",
    }
    assert found.gap.endswith(" and 2 more can't be read")


def test_a_folder_that_can_not_be_opened_is_no_empty_one(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    root = library(tmp_path, {"/claims/herons": text(), "/reviews/deep/x": text()})
    closed = {str(root / "claims"), str(root / "reviews/deep")}  # not by its mode, which counts for nothing as root
    scan = os.scandir

    def refuse(path: str) -> object:
        if str(path) in closed:
            raise PermissionError(13, "Permission denied", str(path))
        return scan(path)

    monkeypatch.setattr(os, "scandir", refuse)
    assert load(root).unread == {"/claims": "Permission denied", "/reviews/deep": "Permission denied"}


def test_a_folder_of_entries_that_leads_nowhere_is_named(tmp_path: Path) -> None:
    root = library(tmp_path, {"/reviews/x": text()})
    (root / "claims").symlink_to(tmp_path / "gone")
    assert "/claims" in load(root).unread


def test_what_lies_beside_the_folders_is_a_problem(tmp_path: Path) -> None:
    root = written(tmp_path, {"/claims/herons": text()})
    (root / "Facts").mkdir()
    for name in ("storks.md", "log.md", ".hidden.md", "notes.txt"):
        (root / name).write_text(text())
    assert [each.partition(":")[0] for each in problems(root)] == ["/Facts", "/storks.md"]


@pytest.mark.parametrize(
    ("index", "why"),
    [
        (None, "it has no index.md"),
        ("# Facts\n", "can't be read"),
        ("---\ntitle: Facts\n---\n", "okf_version"),
        ('---\nokf_version: "0.2"\n---\n', "okf_version"),
        (f'---\nokf_version: "{okf.VERSION}"\n{OWN}home: here\n---\n', "is no address of a folder"),
        (f'---\nokf_version: "{okf.VERSION}"\n{OWN}home: "{HOME}/index.md"\n---\n', "is no address of a folder"),
        (f'---\nokf_version: "{okf.VERSION}"\n{OWN}readers: "local"\n---\n', "needs a newer agent-knowledge"),
        (f'---\nokf_version: "{okf.VERSION}"\nX-Agent_Knowledge-home: "{HOME}"\n---\n', "is misspelt"),
    ],
)
def test_a_folder_that_is_no_library_is_refused(tmp_path: Path, index: str | None, why: str) -> None:
    if index is not None:
        (tmp_path / "index.md").write_text(index)
    with pytest.raises(NoLibrary, match=why):
        load(tmp_path)


def test_a_list_shows_a_title_as_it_is_and_apart_what_does_not_count(tmp_path: Path) -> None:
    others = {"/claims/b": text(status="deprecated"), "/claims/c": text(status="draft")}
    root = library(tmp_path, {"/claims/a": text(title="Use `x` [now] <b>"), **others})
    assert lists(load(root))["claims/index.md"] == (
        "# In use\n\n* [Use \\`x\\` \\[now\\] \\<b\\>](a.md) - herons\n\n"
        "# Not confirmed yet\n\n* [Herons sleep on one leg](c.md) - herons\n\n"
        "# Replaced or withdrawn\n\n* [Herons sleep on one leg](b.md) - herons\n"
    )
