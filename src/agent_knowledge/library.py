"""A library: a folder of entries in the Open Knowledge Format, with lists that lead a reader to them."""

import os
import re
from collections.abc import Iterator, Mapping
from dataclasses import dataclass
from pathlib import Path

from agent_knowledge import okf
from agent_knowledge.cited import pattern
from agent_knowledge.entry import CODE, FOLDERS, OWN, Entry, read
from agent_knowledge.standing import GUESSES, circles

LIST = "index.md"
HEADINGS = {"stable": "In use", "draft": "Not confirmed yet", "deprecated": "Replaced or withdrawn"}
NAMED = 5  # of the files that can't be read: `check` names all
HOME = f"{OWN}home"  # where the library can be read on the web, which is how others cite its entries


# What a link in Markdown leads to: [words](target) or, in a line of its own, [label]: target.  [^1] is a footnote.
_LINK = re.compile(
    r"\[(?!\^)(?:[^\[\]]|\[[^\[\]]*\])*\]\(\s*(?:<([^<>\n]*)>|([^)\s]+))"
    r"|^ {0,3}\[(?!\^)[^\[\]]+\]:\s*(?:<([^<>\n]*)>|(\S+))",
    re.MULTILINE,
)
_ELSEWHERE = re.compile(r"[a-z][a-z0-9+.-]*:|//|#", re.IGNORECASE)  # on the web, or in the same text


class NoLibrary(ValueError):
    """There is no library here, or none that can be read."""


@dataclass(frozen=True)
class Library:
    entries: Mapping[str, Entry]
    unread: Mapping[str, str]  # for each file that can't be read, why
    home: str = ""

    @property
    def gap(self) -> str:
        """What an answer has to say if something is missing from it.  "Not there" and "not read" are not the same."""
        if not self.unread:
            return ""
        first, more = list(self.unread)[:NAMED], len(self.unread) - NAMED
        return f"{', '.join(first)}{f' and {more} more' if more > 0 else ''} can't be read"

    def may_have(self, id: str) -> bool:
        """Whether an entry that is not among the others may be there all the same, in what can't be read."""
        return any(f"{id}.md" == name or id.startswith(f"{name}/") for name in self.unread)


def load(root: Path) -> Library:
    """The library in a folder.  An entry that can't be read is named, and never left out in silence."""
    home = _home(root)
    entries: dict[str, Entry] = {}
    unread: dict[str, str] = {}
    for path in _files(root, unread):
        name = _name(root, path)
        try:
            if path.is_symlink() or not path.is_file():
                raise okf.NotRead("it is no file of its own")
            if path.suffix != ".md":
                raise okf.NotRead("its name doesn't end in .md")
            entry = read(path.read_bytes().decode("utf-8"), name.removesuffix(".md"))
        except (OSError, UnicodeDecodeError, okf.NotRead) as error:
            unread[name] = str(error)
        else:
            entries[entry.id] = entry
    return Library(entries, unread, home)


def _home(root: Path) -> str:
    try:
        fields, _ = okf.read((root / LIST).read_text("utf-8"))
    except FileNotFoundError:
        raise NoLibrary(f"there is no library in {root}: it has no {LIST}") from None
    except (OSError, UnicodeDecodeError, okf.NotRead) as error:
        raise NoLibrary(f"the {LIST} of the library can't be read: {error}") from None
    if fields.get("okf_version") != okf.VERSION:
        raise NoLibrary(f'the {LIST} in {root} doesn\'t say okf_version: "{okf.VERSION}"')
    # a later version may say there who may read the library, and this one would pass over it
    if unknown := [name for name in fields if _ours(name) and name != HOME]:
        raise NoLibrary(f"the {LIST} says {', '.join(unknown)}, which is misspelt or needs a newer agent-knowledge")
    home = fields.get(HOME, "")
    if not isinstance(home, str) or (home and not re.fullmatch(r"https://\S+/blob/[^/\s]+(/\S+)?(?<!\.md)", home)):
        raise NoLibrary(f"{HOME} is no address of a folder, such as https://github.com/acme/facts/blob/main/library")
    return home.rstrip("/")


def _ours(name: str) -> bool:
    return name.casefold().replace("_", "-").startswith("x-agent-know")


def _files(root: Path, unread: dict[str, str]) -> Iterator[Path]:
    """Every file that could be an entry, also one that lies too deep.  A folder that can't be opened is unread."""

    def closed(error: OSError) -> None:
        unread[_name(root, Path(error.filename))] = error.strerror or str(error)

    for top in sorted(root / folder for folder in FOLDERS.values()):
        if top.is_symlink():
            yield top
        elif top.exists():
            for folder, inner, names in os.walk(top, onerror=closed):
                inner.sort()
                paths = [Path(folder, name) for name in sorted([*names, *inner])]
                yield from (path for path in paths if _may_be_entry(path))


def _may_be_entry(path: Path) -> bool:
    return path.name != LIST and not path.name.startswith(".") and (path.is_symlink() or not path.is_dir())


def _name(root: Path, path: Path) -> str:
    return "/" + path.relative_to(root).as_posix()


def problems(root: Path) -> list[str]:
    """All that is wrong with the library in a folder."""
    library = load(root)
    found = [f"{name}: {why}" for name, why in library.unread.items()]
    known = {LIST, "log.md", *FOLDERS.values()}
    found += [
        f"/{path.name}: it is not in {' or '.join(sorted(FOLDERS.values()))}, so nobody finds it"
        for path in sorted(root.iterdir())
        if (path.is_dir() or path.suffix == ".md") and path.name not in known and path.name[0] not in "._"
    ]
    own = pattern(library.home) if library.home else None
    for id, entry in library.entries.items():
        if own and any(own.search(source.address) for source in entry.sources):
            found.append(f"{id}.md: its source is an entry of this library, so say {OWN}rests-on instead")
        if entry.status == "stable" and entry.kind not in GUESSES and not entry.checked_by:
            found.append(f"{id}.md: it is stable, but nobody has confirmed it since it last changed")
        links = {"rests-on": entry.rests_on, "against": entry.against, "superseded_by": (entry.replaced_by,)}
        for name, others in links.items():
            found += [
                f"{id}.md: {name} leads to {other}.md, which is not there"
                for other in others
                if other and other not in library.entries and not library.may_have(other)
            ]
        found += [f"{id}.md: its text links to {link}, {why}" for link, why in _astray(root, entry)]
    found += [f"{id}.md: it rests on itself, by way of others" for id in circles(library.entries)]
    if not library.unread:
        for name, text in lists(library).items():
            path = root / name
            there = path.read_text("utf-8", errors="replace") if path.is_file() else ""
            if there != text:
                found.append(f"{name}: the list is out of date, so run: agent-knowledge lists --library {root}")
    return found


def _astray(root: Path, entry: Entry) -> Iterator[tuple[str, str]]:
    """The links in the text of an entry that lead nowhere, where one can read it on the web."""
    folder = root / FOLDERS[entry.type]
    for found in _LINK.findall(CODE.sub("", entry.body)):
        link = "".join(found)
        if not link or _ELSEWHERE.match(link):
            continue
        try:
            path = okf.file_of(link)
        except ValueError as error:
            yield link, str(error)
        else:
            if path.startswith("/") or not os.path.exists(folder / path):  # which takes any text, however long
                yield link, "which leads nowhere from the folder it is in"


def lists(library: Library) -> dict[str, str]:
    """The list of each folder, for an agent that has no tool.  It says nothing that a day changes.

    A folder without entries has an empty one, which means that no file should be there."""
    texts = {}
    for type, folder in FOLDERS.items():
        entries = [entry for entry in library.entries.values() if entry.type == type]
        text = ""
        for status, heading in HEADINGS.items():
            lines = [
                f"* [{plain(entry.title)}]({entry.id.rpartition('/')[2]}.md) - {', '.join(entry.tags)}\n"
                for entry in entries
                if entry.status == status
            ]
            text += f"# {heading}\n\n{''.join(lines)}\n" if lines else ""
        texts[f"{folder}/{LIST}"] = text.rstrip("\n") + "\n" if text else ""
    return texts


def write_lists(root: Path, library: Library) -> None:
    for name, text in lists(library).items():
        if text:
            (root / name).write_text(text, "utf-8", newline="\n")
        else:
            (root / name).unlink(missing_ok=True)


def plain(text: str) -> str:
    """A text that Markdown shows as it is."""
    return re.sub(r"([\\`*_\[\]<>&#|~!])", r"\\\1", text)
