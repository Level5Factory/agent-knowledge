"""Whether an entry holds: tried on every small library that there can be, against a rule written in another way.

The rule: an entry holds if and only if it, and all that can be reached from it by `rests-on`, is sound by itself, and
none of these is part of a circle.  For all libraries of up to three entries, with every way in which they can rest on
each other, themselves included, and every choice of unsound ones, the code has to say the same.  So it has to for all
of four entries in which none rests on itself.
"""

from collections.abc import Iterator
from dataclasses import replace
from datetime import timedelta
from itertools import permutations, product

import pytest
from sample import DAY, day, text

from agent_knowledge import standing as code
from agent_knowledge.entry import Entry, read

SOUND = read(text(), "/claims/herons")


def libraries(size: int, loops: bool) -> Iterator[tuple[dict[str, Entry], dict[str, set[str]], set[str]]]:
    """Every library of this size: its entries, what each rests on, and which are sound by themselves."""
    ids = [f"/claims/{letter}" for letter in "abcd"[:size]]
    pairs = [(above, below) for above in ids for below in ids if loops or above != below]
    for chosen in product((False, True), repeat=len(pairs)):
        grounds: dict[str, set[str]] = {id: set() for id in ids}
        for (above, below), is_there in zip(pairs, chosen, strict=True):
            if is_there:
                grounds[above].add(below)
        for states in product((False, True), repeat=size):
            sound = {id for id, state in zip(ids, states, strict=True) if state}
            status = {id: "stable" if id in sound else "deprecated" for id in ids}
            entries = {id: replace(SOUND, id=id, rests_on=tuple(sorted(grounds[id])), status=status[id]) for id in ids}
            yield entries, grounds, sound


def reach(grounds: dict[str, set[str]], start: str) -> set[str]:
    """All that an entry rests on, near or far.  It is in there itself only if it is part of a circle."""
    found = set(grounds[start])
    while more := {below for id in found for below in grounds[id]} - found:
        found |= more
    return found


def holds(entries: dict[str, Entry]) -> set[str]:
    return {id for id, why in code.standing(entries, DAY).items() if not why}


@pytest.mark.parametrize(("size", "loops", "count"), [(1, True, 4), (2, True, 64), (3, True, 4096), (4, False, 65536)])
def test_the_code_agrees_with_the_rule_on_every_small_library(size: int, loops: bool, count: int) -> None:
    tried = 0
    for entries, grounds, sound in libraries(size, loops):
        tried += 1
        far = {id: reach(grounds, id) for id in entries}
        expected = {
            id for id in entries if {id} | far[id] <= sound and not any(each in far[each] for each in {id} | far[id])
        }
        assert holds(entries) == expected, (grounds, sound)
        assert code.circles(entries) == [id for id in entries if id in far[id]]
        for id in entries:
            assert code.resting_on(entries, id) == [other for other in entries if id in far[other] and other != id]
    assert tried == count  # so that nobody mistakes an empty search for a proof


def test_what_falls_is_exactly_what_rests_on_it() -> None:
    """Take back one entry of a library in which all hold: then it and all that rest on it fall, and no other."""
    for entries, _, sound in libraries(4, False):
        if len(sound) == 4 and len(holds(entries)) == 4:
            for id in entries:
                after = holds(entries | {id: replace(entries[id], status="deprecated")})
                assert set(entries) - after == {id, *code.resting_on(entries, id)}


def test_an_entry_lasts_until_the_first_day_that_makes_it_fall() -> None:
    days = [day(f"2030-0{month}-01") for month in (3, 4, 5)]
    tried = 0
    for entries, _, sound in libraries(3, False):
        if len(sound) == 3 and len(holds(entries)) == 3:
            for order in permutations(days):
                dated = {
                    id: replace(entry, look_again=when)
                    for (id, entry), when in zip(entries.items(), order, strict=True)
                }
                for id in dated:
                    tried += 1
                    until = code.lasts(dated, id)
                    assert until in days and code.standing(dated, until - timedelta(seconds=1))[id] == []
                    assert code.standing(dated, until)[id] != []
    assert tried == 25 * 6 * 3  # there are 25 ways in which three can rest on each other without a circle


@pytest.mark.parametrize(
    ("changes", "why"),
    [
        ({"status": "deprecated"}, "withdrawn"),
        ({"status": "deprecated", "superseded_by": "/claims/storks.md"}, "replaced by /claims/storks"),
        ({"status": "draft"}, "a draft"),
        ({"own_kind": "assumed", "own_wrong_if": "One lies down."}, "only an assumption"),
        ({"own_kind": "opinion"}, "only an opinion"),
        ({"verified": None}, "checked by nobody but its writer"),
        ({"stale_after": "2030-02-01"}, "due for another look"),
    ],
)
def test_each_doubt_is_said(changes: dict[str, str], why: str) -> None:
    assert code.doubts(read(text(**changes), "/claims/herons"), DAY) == [why]


def test_a_check_that_lies_in_the_future_counts_for_nothing() -> None:
    entry = read(text(verified=[{"by": "process:second-reader", "at": "2030-03-01"}]), "/claims/herons")
    assert code.doubts(entry, DAY) == ["written or checked on a day that has not come yet"]
    assert not code.doubts(entry, day("2030-03-01"))


def test_an_entry_is_due_from_the_first_moment_of_its_day() -> None:
    assert not code.doubts(SOUND, day("2030-03-31T23:59:59Z"))
    assert code.doubts(SOUND, day("2030-04-01")) == ["due for another look"]


def test_a_ground_that_is_not_there_does_not_hold() -> None:
    entries = {SOUND.id: replace(SOUND, rests_on=("/claims/storks",))}
    assert code.standing(entries, DAY)[SOUND.id] == ["rests on /claims/storks, which doesn't hold"]
    entries = {SOUND.id: replace(SOUND, rests_on=("/claims/storks", "/claims/cranes"))}
    assert code.standing(entries, DAY)[SOUND.id] == ["rests on /claims/storks, /claims/cranes, which don't hold"]
