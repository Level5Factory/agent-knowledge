"""One entry of a library: a statement about the outside world, how it is known, and when to look again.

An entry is a file in the Open Knowledge Format.  What that format has a field for goes there.  The rest goes into keys
that start with x-agent-knowledge-, which it leaves to its users.  docs/ENTRIES.md describes them.
"""

import re
from collections.abc import Collection, Mapping
from dataclasses import dataclass
from datetime import datetime, timedelta
from typing import Any

from agent_knowledge import okf

OWN = "x-agent-knowledge-"
FOLDERS = {"Claim": "claims", "Review": "reviews"}
KINDS = ("measured", "read", "inferred", "assumed", "opinion")
PACES = {"fast": 90, "medium": 180, "slow": 365}  # how soon it may change: the days until somebody looks again
LONGEST_TITLE, LONGEST_CLAIM = 200, 1200  # characters: a reader pays for each

_ID = re.compile(rf"/({'|'.join(FOLDERS.values())})/[a-z0-9]+(-[a-z0-9]+)*")
_KEYS = {"kind", "pace", "limits", "rests-on", "against", "wrong-if", "asked"}
_SOURCE_KEYS = {"read", "where"}
_LABEL = re.compile(r"\[\^([^\]\s]+)\]")
CODE = re.compile(r"```.*?```|`[^`\n]*`", re.DOTALL)


@dataclass(frozen=True)
class Source:
    address: str
    title: str = ""
    id: str = ""
    where: str = ""  # the place in it, such as "Table 3"
    read: str = ""  # the day on which somebody read it


@dataclass(frozen=True)
class Entry:
    id: str  # its path from the top of the library without the end, such as /claims/a-name
    type: str
    title: str
    kind: str
    pace: str = ""
    body: str = ""
    tags: tuple[str, ...] = ()
    status: str = "stable"
    replaced_by: str = ""
    written_by: str = ""
    looked_at: datetime | None = None  # when somebody last wrote or confirmed it as it stands
    checked_by: tuple[str, ...] = ()  # who confirmed it as it stands, without the one who wrote it
    look_again: datetime | None = None
    sources: tuple[Source, ...] = ()
    limits: str = ""  # what it doesn't show
    rests_on: tuple[str, ...] = ()  # the entries that it follows from
    against: tuple[str, ...] = ()  # the entries that speak against it
    wrong_if: str = ""  # what would show that it is wrong
    asked: tuple[str, ...] = ()  # questions that it answers, in words that it doesn't use itself


def read(text: str, id: str) -> Entry:
    """The entry in a file.  One that breaks a rule is an okf.NotRead that names every rule it breaks."""
    found, body = okf.read(text)
    fields = okf.given(found)
    wrong = okf.problems(fields) + _misspelt(fields)
    if not wrong:
        try:
            entry = _entry(fields, body.strip(), id)
            wrong = problems(entry, fields)
        except (AttributeError, KeyError, OverflowError, TypeError, ValueError) as error:
            wrong = [f"a field holds something else than it should: {error!r}"]
    if wrong:
        raise okf.NotRead("; ".join(wrong))
    return entry


def problems(entry: Entry, fields: Mapping[str, Any]) -> list[str]:
    """What is wrong with an entry by itself.  Whether the entries it names are there is for the library to say."""
    found = []
    if not _ID.fullmatch(entry.id):
        found.append("its name takes small letters and digits, with - between the words")
    if entry.type not in FOLDERS:
        found.append(f"type is none of {', '.join(FOLDERS)}")
    elif entry.id.split("/")[1] != FOLDERS[entry.type]:
        found.append(f"a {entry.type} belongs in {FOLDERS[entry.type]}/")
    if entry.kind not in KINDS:
        found.append(f"{OWN}kind is none of {', '.join(KINDS)}")
    if not entry.title.strip() or len(entry.title) > LONGEST_TITLE:
        found.append(f"it needs a title of at most {LONGEST_TITLE} characters")
    if entry.type == "Claim" and len(entry.body) > LONGEST_CLAIM:
        found.append(f"a claim takes at most {LONGEST_CLAIM} characters, so make it two")
    if not entry.tags:
        found.append("it needs a tag")
    if not entry.written_by or "at" not in okf.given(fields.get("generated", {})):
        found.append("generated has to say by whom and when")
    if entry.status != "deprecated":
        found += _again(entry)
    found += _grounds(entry)
    for source in entry.sources:
        if not source.address.startswith("https://"):
            found.append(f"nobody can follow the source {source.address}: it takes an address with https")
        if not source.where or not source.read:
            found.append(f"the source {source.address} doesn't say where in it, or on which day it was read")
        else:
            okf.moment(source.read)
    labels = set(_LABEL.findall(CODE.sub("", entry.body)))
    if missing := labels - {source.id for source in entry.sources}:
        found.append(f"the text cites {', '.join(sorted(missing))}, which is no source")
    if entry.id in (*entry.rests_on, *entry.against, entry.replaced_by):
        found.append("it names itself")
    return found


def _again(entry: Entry) -> list[str]:
    """Nobody puts off the next look without a look: it is so many days after the last one, or sooner."""
    if entry.pace not in PACES:
        return [f"{OWN}pace is none of {', '.join(PACES)}"]
    if not entry.look_again:
        return ["stale_after has to say when to look again"]
    if entry.looked_at and entry.look_again > entry.looked_at + timedelta(days=PACES[entry.pace]):
        return [f"stale_after is more than {PACES[entry.pace]} days after somebody last looked"]
    return []


def _grounds(entry: Entry) -> list[str]:
    """What is missing for its kind: each says in another way how the statement is known."""
    if entry.kind in ("measured", "read"):
        if not entry.sources or not entry.limits:
            return [f"what was {entry.kind} needs a source, and {OWN}limits with what it doesn't show"]
    elif entry.kind == "inferred" and not entry.rests_on:
        return [f"what was inferred needs {OWN}rests-on with the entries it follows from"]
    elif entry.kind == "assumed" and not entry.wrong_if:
        return [f"what is assumed needs {OWN}wrong-if with what would show that it is wrong"]
    return []


def _entry(fields: Mapping[str, Any], body: str, id: str) -> Entry:
    written = fields.get("generated", {})
    author = written.get("by", "")
    confirmed = [event["at"] for event in okf.listed(fields, "verified") if event["by"] in okf.current(fields)]
    looks = [okf.moment(at) for at in (written.get("at"), *confirmed) if at]
    again = fields.get("stale_after")
    return Entry(
        id=id,
        type=fields["type"],
        title=_text(fields, "title"),
        kind=_text(fields, f"{OWN}kind"),
        pace=_text(fields, f"{OWN}pace"),
        body=body,
        tags=_texts(fields, "tags"),
        status=_text(fields, "status") or "stable",
        replaced_by=_id(fields.get("superseded_by", "")),
        written_by=author,
        looked_at=max(looks, default=None),
        checked_by=tuple(by for by in okf.current(fields) if by.strip().casefold() != author.strip().casefold()),
        look_again=okf.moment(again) if again else None,
        sources=tuple(_source(each) for each in okf.listed(fields, "sources")),
        limits=_text(fields, f"{OWN}limits"),
        rests_on=tuple(map(_id, _texts(fields, f"{OWN}rests-on"))),
        against=tuple(map(_id, _texts(fields, f"{OWN}against"))),
        wrong_if=_text(fields, f"{OWN}wrong-if"),
        asked=_texts(fields, f"{OWN}asked"),
    )


def _source(given: Mapping[str, Any]) -> Source:
    return Source(
        address=_text(given, "resource"),
        title=_text(given, "title"),
        id=_text(given, "id"),
        where=_text(given, f"{OWN}where"),
        read=_text(given, f"{OWN}read"),
    )


def _misspelt(fields: Mapping[str, Any]) -> list[str]:
    """A slip in one of our own names, which would otherwise go unseen, because the format allows any."""
    sources = [each for each in okf.listed(fields, "sources") if isinstance(each, dict)]
    names = {name for name in fields if _ours(name, _KEYS)}
    names |= {name for each in sources for name in each if _ours(name, _SOURCE_KEYS)}
    return [f"{name} is no field of an entry" for name in sorted(names)]


def _ours(name: str, keys: Collection[str]) -> bool:
    """Whether a name was meant to be one of ours, but isn't."""
    if name.removeprefix(OWN) in keys and name.startswith(OWN):
        return False
    plain = name.casefold().replace("_", "-")
    return plain.startswith("x-agent-know") or plain in keys


def _text(fields: Mapping[str, Any], name: str) -> str:
    value = fields.get(name, "")
    if not isinstance(value, str) or len(value.strip().splitlines()) > 1:
        raise ValueError(f"{name} is no text of one line")
    return value.strip()


def _texts(fields: Mapping[str, Any], name: str) -> tuple[str, ...]:
    values = okf.listed(fields, name)
    if not all(isinstance(value, str) and len(value.strip().splitlines()) == 1 for value in values):
        raise ValueError(f"{name} holds something else than texts of one line")
    return tuple(value.strip() for value in values)


def _id(path: str) -> str:
    """The id that a path such as /claims/a-name.md stands for."""
    id = path.removesuffix(".md")
    if path and (id == path or not _ID.fullmatch(id)):
        raise ValueError(f"{path!r} is no path of an entry, such as /claims/a-name.md")
    return id
