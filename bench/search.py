"""How well the library is found, and whether it says so when it has nothing.

    python bench/search.py [--library FOLDER] [--questions FILE] [--misses]

The questions come from agents that had not seen the entries, and another agent said which entries answer each.  So many
have no answer here, as in real use.  Every number is shown for `find` as it is, for the same without the questions that
entries carry, and both also for plain search by words (BM25), which gives its three best whatever they are.
"""

import argparse
import json
import sys
from collections.abc import Sequence
from dataclasses import dataclass, replace
from datetime import datetime
from pathlib import Path

from agent_knowledge.answer import MOST, ask
from agent_knowledge.cli import here
from agent_knowledge.library import Library, load
from agent_knowledge.search import ranked

QUESTIONS = Path(__file__).parent / "second.json"  # the numbers in the search were chosen on first.json


@dataclass(frozen=True)
class Question:
    text: str
    answers: tuple[str, ...]  # the entries that settle it
    partly: tuple[str, ...]  # those that help with a side of it


@dataclass(frozen=True)
class Score:
    answerable: int
    found: int  # an entry that settles it is shown as an answer
    near: int  # it is shown as the nearest, or named by its title
    unanswerable: int
    answered: int  # something is shown as an answer, although no entry even helps
    shown: int  # how many entries are shown as answers in all
    of_use: int  # how many of them settle the question or help


def read(file: Path) -> list[Question]:
    rows = json.loads(file.read_text("utf-8"))
    return [Question(row["question"], tuple(row["answers"]), tuple(row["partly"])) for row in rows]


def score(library: Library, questions: Sequence[Question], plain: bool = False) -> Score:
    counts = dict.fromkeys(Score.__dataclass_fields__, 0)
    for question in questions:
        ids, nearest = got(library, question.text, plain)
        useful = {*question.answers, *question.partly}
        counts["shown"] += len(ids)
        counts["of_use"] += len(useful & set(ids))
        if question.answers:
            counts["answerable"] += 1
            counts["found"] += bool(set(ids) & set(question.answers))
            counts["near"] += bool(set(nearest) & set(question.answers))
        elif not useful:
            counts["unanswerable"] += 1
            counts["answered"] += bool(ids)
    return Score(**counts)


def got(library: Library, question: str, plain: bool = False) -> tuple[list[str], list[str]]:
    """The entries that a question gets as an answer, and if there are none, the nearest."""
    if plain:
        return [hit.entry.id for hit in ranked(library.entries.values(), question)[:MOST]], []
    answer = ask(library, question, day(library))
    return [entry.id for entry in answer.entries], [entry.id for entry in answer.nearest]


def day(library: Library) -> datetime:
    """The last day on which somebody looked at an entry, so that a score doesn't change by itself."""
    return max(entry.looked_at for entry in library.entries.values() if entry.looked_at)


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--library", type=Path, default=here())
    parser.add_argument("--questions", type=Path, default=QUESTIONS, help="second.json, unless given")
    parser.add_argument("--misses", action="store_true", help="also show each question that went wrong")
    given = parser.parse_args(argv)
    library, questions = load(given.library), read(given.questions)
    gone = {id for question in questions for id in (*question.answers, *question.partly)} - set(library.entries)
    if library.gap or gone:
        print(
            library.gap or f"the questions name entries that are not there: {', '.join(sorted(gone))}", file=sys.stderr
        )
        return 2
    bare = replace(library, entries={id: replace(entry, asked=()) for id, entry in library.entries.items()})
    print(f"{len(library.entries)} entries, {len(questions)} questions\n")
    print("| Search | Right entry shown | Only among the nearest | Something shown though it has nothing | Of use |")
    print("| --- | --- | --- | --- | --- |")
    searches = {
        "`find`": (library, False),
        "`find` without `asked`": (bare, False),
        "BM25": (library, True),
        "BM25 without `asked`": (bare, True),
    }
    for name, (one, plain) in searches.items():
        has = score(one, questions, plain)
        print(
            f"| {name} | {share(has.found, has.answerable)} | {share(has.near, has.answerable)} "
            f"| {share(has.answered, has.unanswerable)} | {share(has.of_use, has.shown)} |"
        )
    if given.misses:
        for question in questions:
            ids, nearest = got(library, question.text)
            if question.answers and not {*ids, *nearest} & set(question.answers):
                print(f"\nmissed: {question.text}\n  has: {', '.join(question.answers)}")
                print(f"  got: {', '.join(ids + nearest)}")
            elif ids and not question.answers and not question.partly:
                print(f"\nanswered: {question.text}\n  got: {', '.join(ids)}")
    return 0


def share(part: int, whole: int) -> str:
    return f"{part} of {whole} ({100 * part / whole:.0f}%)" if whole else "none"


if __name__ == "__main__":
    sys.exit(main())
