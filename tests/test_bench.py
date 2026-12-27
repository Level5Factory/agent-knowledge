"""The library itself, and how well it is found: none of it may get worse without a word beside the limit."""

import tomllib
from pathlib import Path

import pytest
from sample import text

from agent_knowledge import okf
from agent_knowledge.answer import ask
from agent_knowledge.entry import read
from agent_knowledge.library import Library, load, problems
from agent_knowledge.mcp import TOOL, USE
from bench.search import QUESTIONS, Question, Score, score
from bench.search import read as questions

TOP = Path(__file__).parent.parent
LIMITS = tomllib.loads((TOP / "tests" / "limits.toml").read_text("utf-8"))
HERE = load(TOP / "library")


def test_nothing_is_wrong_with_the_library() -> None:
    assert problems(TOP / "library") == []


def test_the_questions_name_entries_that_are_there() -> None:
    files = [QUESTIONS.parent / f"{name}.json" for name in LIMITS["search"]]
    named = {id for file in files for question in questions(file) for id in (*question.answers, *question.partly)}
    assert named <= set(HERE.entries)


@pytest.mark.parametrize("when", ["2026-12-28", "2027-04-15", "2027-07-01", "2028-01-01"])
def test_whoever_asks_with_a_title_gets_that_entry_whether_it_holds_or_not(when: str) -> None:
    at = okf.moment(when)
    shown = {id: ask(HERE, entry.title, at).entries for id, entry in HERE.entries.items()}
    assert [id for id, entries in shown.items() if id not in {entry.id for entry in entries}] == []


@pytest.mark.parametrize("name", sorted(LIMITS["search"]))
def test_the_search_is_as_good_as_it_was(name: str) -> None:
    got, limit = score(HERE, questions(QUESTIONS.parent / f"{name}.json")), LIMITS["search"][name]
    assert got.found >= limit["found"]
    assert got.found + got.near >= limit["found_or_near"]
    assert got.answered <= limit["answered"]


def test_what_stands_in_every_prompt_stays_short() -> None:
    assert len(str(TOOL)) + len(USE) <= LIMITS["tool"]


@pytest.mark.parametrize(
    ("question", "expected"),
    [
        (Question("herons", ("/claims/herons",), ()), Score(1, 1, 0, 0, 0, 1, 1)),
        (Question("herons", ("/claims/storks",), ()), Score(1, 0, 0, 0, 0, 1, 0)),
        (Question("herons", (), ("/claims/herons",)), Score(0, 0, 0, 0, 0, 1, 1)),
        (Question("herons", (), ()), Score(0, 0, 0, 1, 1, 1, 0)),
        (Question("football for herons", ("/claims/herons",), ()), Score(1, 0, 1, 0, 0, 0, 0)),
        (Question("football for herons", ("/claims/storks",), ()), Score(1, 0, 0, 0, 0, 0, 0)),
        (Question("football", ("/claims/herons",), ()), Score(1, 0, 0, 0, 0, 0, 0)),
        (Question("football", (), ()), Score(0, 0, 0, 1, 0, 0, 0)),
    ],
)
def test_the_score_counts_what_it_says(question: Question, expected: Score) -> None:
    heron = read(text(), "/claims/herons")
    assert score(Library({heron.id: heron}, {}), [question]) == expected
