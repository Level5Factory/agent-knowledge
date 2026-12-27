"""Which entries the files of a project cite, so that it learns when one of them doesn't hold any more."""

import codecs
import os
import re
from collections.abc import Iterator
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import unquote

from agent_knowledge.entry import FOLDERS

PASSED_OVER = {".git", "node_modules", "__pycache__", ".venv"}
LARGEST = 5_000_000  # bytes: a larger file is no text that somebody wrote


@dataclass(frozen=True)
class Citation:
    file: str
    line: int
    id: str


def pattern(home: str) -> re.Pattern[str]:
    """What a link to an entry looks like, on any branch, tag or commit."""
    repository, _, rest = home.partition("/blob/")
    folder = rest.partition("/")[2]
    place = re.escape(repository.partition("://")[2])
    start = rf"(?:www\.)?{place}/(?:blob|raw|tree|blame|edit)"
    if place.startswith("github\\.com/"):
        start = rf"(?:{start}|raw\.githubusercontent\.com/{place.partition('/')[2]})"
    inside = f"/{re.escape(folder)}" if folder else ""
    kinds = "|".join(FOLDERS.values())
    before = (
        r"[^\s?#:\"'<>|()\[\]{},]{1,250}?"  # the branch, which has no colon, so that no link runs into the next one
    )
    link = rf"https?://{start}/{before}{inside}(/(?:{kinds})/(?!index(?:\.md)?(?![\w%-]))[\w%-]+)"
    return re.compile(link, re.IGNORECASE)


def citations(root: Path, home: str) -> tuple[list[Citation], list[str]]:
    """The citations in the files of a folder, or in one file, and what could not be read."""
    link = pattern(home)
    found: list[Citation] = []
    unread: list[str] = []
    for path in _files(root, unread):
        name = path.relative_to(root).as_posix() if path != root else path.name
        try:
            with path.open("rb") as file:
                data = file.read(LARGEST + 1)
        except OSError as error:
            unread.append(f"{name}: {error.strerror}")
            continue
        wide = data.startswith((codecs.BOM_UTF16_LE, codecs.BOM_UTF16_BE))  # as some programs on Windows write
        if b"\0" in data and not wide:  # a picture or a program
            continue
        if len(data) > LARGEST:
            unread.append(f"{name}: too large")
            continue
        for number, line in enumerate(data.decode("utf-16" if wide else "utf-8", "replace").splitlines(), 1):
            found += [Citation(name, number, unquote(each).lower()) for each in link.findall(line)]
    return found, unread


def _files(root: Path, unread: list[str]) -> Iterator[Path]:
    """The files of a folder.  A link is followed only to a file elsewhere, because what lies inside is read anyway."""
    if root.is_file():
        yield root
        return
    if not root.is_dir():
        raise NotADirectoryError(f"{root} is not there")
    top = root.resolve()
    for folder, inner, names in os.walk(root, onerror=lambda error: unread.append(str(error))):
        inner[:] = sorted(set(inner) - PASSED_OVER)
        for path in (Path(folder, name) for name in [*sorted(names), *inner]):
            if path.is_symlink() and Path(os.path.realpath(path)).is_relative_to(top):  # also one that leads to itself
                continue
            if path.is_file():  # and no pipe or device, which might never end
                yield path
            elif path.is_symlink() and path.is_dir():
                unread.append(f"{path.relative_to(root).as_posix()}: leads out of the folder, so give it by itself")
