"""An answer from a library, as a model, a program or a person gets to read it, within a number of tokens.

The same question gets the same letters until an entry changes or its day to look again comes, so that a server can read
a prompt with it from its cache.
"""

import json
import posixpath
import re
import unicodedata
from collections.abc import Collection, Iterable, Iterator, Mapping, Sequence
from dataclasses import dataclass, field, replace
from datetime import datetime
from pathlib import Path
from typing import Any

from agent_knowledge.entry import FOLDERS, Entry
from agent_knowledge.library import Library
from agent_knowledge.search import fitting, nearest, ranked, words
from agent_knowledge.standing import lasts, standing

BUDGET = 1000  # tokens
MOST = 3  # entries: more hardly ever brought what the first three had not
NOTHING = "Nothing here clearly answers that. This says nothing about whether it is true."
NAMED = 5  # of those that are left out, or of the words that no entry has
LONGEST_WORD = 40  # letters: in some scripts a whole sentence is one word
_LINK = re.compile(r"\]\(([^):\s]+)\.md\)")
# up to a space or a sign that ends a word, also those of Chinese and Japanese
_WORD = re.compile(r"[^\s;:!?()\[\]{}\"/\u3001\u3002\u300c-\u3011\uff01\uff08\uff09\uff0c\uff0e\uff1a\uff1b\uff1f]+")


@dataclass(frozen=True)
class Answer:
    entries: tuple[Entry, ...]
    doubts: Mapping[str, Sequence[str]]  # for each entry, why it can't be relied on
    left_out: tuple[Entry, ...] = ()  # what fitted the question less well, or not into the budget
    nearest: tuple[Entry, ...] = ()  # if nothing fits well enough: what is worth a look all the same
    not_covered: tuple[str, ...] = ()  # the words of the question that none of the entries has
    problem: str = ""  # what could not be read, so that the answer may lack something
    whole: int = 1  # how many of the nearest are shown whole, and not by their titles only
    until: Mapping[str, datetime] = field(default_factory=dict)  # for each that holds, when it stops if nobody looks

    def text(self) -> str:
        parts = [shown(entry, self.doubts[entry.id]) for entry in self.entries]
        if self.left_out:
            marked = [f"{each.id}{_mark(self.doubts[each.id])}" for each in self.left_out]
            parts.append(f"Not shown, but may fit too: {_few(marked)}")
        elif not self.entries and not self.problem:
            parts.append(NOTHING)
        if first := self.nearest[: self.whole]:
            near = "\n\n".join(shown(entry, self.doubts[entry.id]) for entry in first)
            parts.append(f"The nearest, which may be about something else:\n\n{near}")
        if others := self.nearest[self.whole :]:
            titles = "\n".join(f"{each.id}: {each.title}{_mark(self.doubts[each.id])}" for each in others)
            parts.append(f"{'Also near' if first else 'The nearest'}. To read one, ask again with its title:\n{titles}")
        if self.entries and self.not_covered:
            parts.append(f"Nothing above speaks of: {_few(self.not_covered)}. Say so if the answer needs it.")
        if self.problem:
            parts.append(f"Could not look everywhere: {self.problem}")
        return "\n\n".join(parts)

    def data(self, home: str = "") -> dict[str, Any]:
        """The same for a program, which may want to choose, order and cut by itself.  Where an entry is only named, its
        text is empty, and `tokens` says how many it would take."""

        def told(entry: Entry, whole: bool = True) -> dict[str, Any]:
            text = shown(entry, self.doubts[entry.id], home=home)
            return {
                "id": entry.id,
                "title": entry.title,
                "type": entry.type,
                "kind": entry.kind,
                "tags": entry.tags,
                "holds": not self.doubts[entry.id],
                "doubts": self.doubts[entry.id],
                "holds_until": f"{self.until[entry.id]:%Y-%m-%d}" if entry.id in self.until else "",
                "address": f"{home}{entry.id}.md" if home else "",
                "tokens": size(text),
                "text": text if whole else "",
            }

        return {
            "entries": [told(entry) for entry in self.entries],
            "left_out": [told(entry, whole=False) for entry in self.left_out],
            "nearest": [told(entry, number < self.whole) for number, entry in enumerate(self.nearest)],
            "not_covered": self.not_covered,
            "problem": self.problem,
        }


def ask(
    library: Library,
    question: str,
    now: datetime,
    tags: Collection[str] = (),
    budget: int = BUDGET,
    most: int = MOST,
) -> Answer:
    """What the library has on a question: first what holds, each part in the order in which it fits the question.

    If the entry that fits best doesn't hold, it is chosen right after the first that does, so that nobody takes it for
    a gap.  The budget is for the whole text.  If not even the names of what fits go into it, they come all the same.
    """
    doubts = standing(library.entries, now)
    hits = ranked(library.entries.values(), question, tags)
    found = [hit.entry for hit in fitting(hits)]

    def in_order(entries: Iterable[Entry]) -> tuple[Entry, ...]:
        return tuple(sorted(entries, key=lambda entry: bool(doubts[entry.id])))

    def until(entries: Iterable[Entry]) -> dict[str, datetime]:
        return {each.id: day for each in entries if not doubts[each.id] and (day := lasts(library.entries, each.id))}

    if not found:
        near = in_order(hit.entry for hit in nearest(hits)[:most])
        for some in _ways_to_show(near):
            answer = replace(some, doubts=doubts, problem=library.gap, until=until(near))
            if size(answer.text()) <= budget:
                return answer
        return Answer((), doubts, problem=library.gap)

    def with_these(taken: Sequence[Entry]) -> Answer:
        left_out = tuple(entry for entry in found if entry not in taken)
        gone = _not_covered(taken, question)
        return Answer(in_order(taken), doubts, left_out, (), gone, library.gap, until=until(found))

    best, others = found[0], list(in_order(found[1:]))
    first = [others.pop(0)] if doubts[best.id] and others and not doubts[others[0].id] else []
    found = [*first, best, *others]
    answer = with_these([])
    for entry in found:
        more = with_these([*answer.entries, entry])
        if len(more.entries) <= most and size(more.text()) <= budget:  # one that is too long gives way to the next
            answer = more
    return answer


def _ways_to_show(near: Sequence[Entry]) -> Iterator[Answer]:
    """The nearest entries, in the order in which to try whether they go into the budget: one whole and the others by
    their titles, then fewer titles, then another one whole, and at last nothing but titles."""
    for first in near:
        others = [entry for entry in near if entry is not first]
        for many in range(len(others), -1, -1):
            yield Answer((), {}, nearest=(first, *others[:many]))
    for many in range(len(near), 0, -1):
        yield Answer((), {}, nearest=tuple(near[:many]), whole=0)


def _not_covered(entries: Collection[Entry], question: str) -> tuple[str, ...]:
    """The words of a question that none of the entries has, as they stand in it.  Whoever answers should name them."""
    there: set[str] = set()
    for entry in entries:
        there |= {*words(" ".join((entry.title, *entry.tags, *entry.asked, entry.body, entry.limits, entry.wrong_if)))}
    said = _WORD.findall(unicodedata.normalize("NFC", question))
    missing = [word.strip(",.'`*_") for word in said if (stems := set(words(word))) and not stems <= there]
    short = [word if len(word) <= LONGEST_WORD else word[:LONGEST_WORD] + "…" for word in missing]
    return tuple(dict.fromkeys(short)) if entries else ()


def _few(names: Sequence[str]) -> str:
    return ", ".join(names[:NAMED]) + (f" and {len(names) - NAMED} more" if len(names) > NAMED else "")


def log(file: Path, question: str, answer: Answer, now: datetime) -> None:
    """Add a line on what was asked and what came back, so that somebody can count later what is of use."""
    line = {
        "at": now.isoformat(timespec="seconds"),
        "question": question,
        "entries": [entry.id for entry in answer.entries],
        "left_out": [entry.id for entry in answer.left_out],
        "nearest": [entry.id for entry in answer.nearest],
        "not_covered": answer.not_covered,
        "tokens": size(answer.text()),
    }
    # half of a sign that a program cut in two becomes an escape, which JSON allows
    with file.open("a", encoding="utf-8", errors="backslashreplace", newline="\n") as out:
        out.write(json.dumps(line, ensure_ascii=False) + "\n")


def size(text: str) -> int:
    """How many tokens a text has at most, roughly.  Vendors count differently, so whoever asks makes the last cut."""
    return -(-len(text.encode("utf-8", "replace")) // 3)


def shown(entry: Entry, why: Sequence[str], dates: bool = False, home: str = "") -> str:
    """An entry with all that says how far to rely on it.  With `home` it is named by its address on the web.

    The day on which a source was read comes only with `dates`, because models take it for the day until which the
    statement is true.  Whether it can still be relied on is worked out here, and not left to them.
    """
    holds = "holds" if not why else "don't rely on it: " + ", ".join(why)
    name = f"{home}{entry.id}.md" if home else entry.id
    lines = [f"[{name}] {entry.title}", f"({entry.kind}; {holds})"]
    body = _LINK.sub(lambda link: _named(entry, link), entry.body)
    lines += [f"> {line}" for line in body.splitlines()]  # so that it can't look like another entry
    if entry.limits:
        lines.append(f"Doesn't show: {entry.limits}")
    if entry.wrong_if:
        lines.append(f"Wrong if: {entry.wrong_if}")
    if entry.against:
        lines.append(f"Speaks against it: {', '.join(entry.against)}")
    if grounds := [id for id in entry.rests_on if f"]({id})" not in body]:  # the text links to the others
        lines.append(f"Rests on: {', '.join(grounds)}")
    for source in entry.sources:
        label = f" {source.id}" if len(entry.sources) > 1 else ""
        lines.append(f"Source{label}: {source.address} ({source.where}{f', read on {source.read}' if dates else ''})")
    if dates and entry.look_again:
        lines.append(f"Look again on {entry.look_again:%Y-%m-%d}")
    return "\n".join(lines)


def _named(entry: Entry, link: re.Match[str]) -> str:
    """A link to another entry as the name by which it can be asked for.  Files link from the folder they are in."""
    id = posixpath.normpath(posixpath.join(posixpath.dirname(entry.id), link[1]))
    return f"]({id})" if id.startswith(tuple(f"/{folder}/" for folder in FOLDERS.values())) else link[0]


def _mark(why: Collection[str]) -> str:
    return f" (don't rely on it: {', '.join(why)})" if why else ""


def one_line(entry: Entry, why: Collection[str]) -> str:
    return f"{entry.id}: {'; '.join(why) or 'holds'}: {entry.title}"
