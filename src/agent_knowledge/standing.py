"""Whether an entry can be relied on today, and what else falls if it can't.

An entry holds if nothing speaks against it by itself and if all that it rests on holds.  So one that is withdrawn takes
along everything that was built on it, however far away, until somebody has looked at that again.
"""

from collections import defaultdict, deque
from collections.abc import Collection, Mapping, Sequence
from datetime import datetime

from agent_knowledge.entry import Entry

GUESSES = {"assumed": "only an assumption", "opinion": "only an opinion"}  # which no check by a second reader mends


def doubts(entry: Entry, now: datetime) -> list[str]:
    """Why an entry can't be relied on, by itself."""
    if entry.status == "deprecated":
        return [f"replaced by {entry.replaced_by}" if entry.replaced_by else "withdrawn"]
    found = []
    if entry.status != "stable":
        found.append("a draft")
    if entry.kind in GUESSES:
        found.append(GUESSES[entry.kind])
    elif not entry.checked_by:
        found.append("checked by nobody but its writer")
    if not entry.look_again or now >= entry.look_again:
        found.append("due for another look")
    if entry.looked_at and entry.looked_at > now:
        found.append("written or checked on a day that has not come yet")
    return found


def standing(entries: Mapping[str, Entry], now: datetime) -> dict[str, list[str]]:
    """For each entry, why it can't be relied on.  An empty list says that it holds."""
    own = {id: doubts(entry, now) for id, entry in entries.items()}
    grounds = {id: list(dict.fromkeys(entry.rests_on)) for id, entry in entries.items()}
    holds = _holding({id for id, why in own.items() if not why}, grounds)
    fallen = {id: [ground for ground in grounds[id] if ground not in holds] for id in entries}
    return {id: own[id] + ([_resting(fallen[id])] if fallen[id] else []) for id in entries}


def _resting(fallen: Sequence[str]) -> str:
    return f"rests on {', '.join(fallen)}, which {'do' if len(fallen) > 1 else 'does'}n't hold"


def _holding(sound: Collection[str], grounds: Mapping[str, Collection[str]]) -> set[str]:
    """The entries that hold.  Each is added only after all that it rests on, so none in a circle ever is."""
    waits = {id: len(grounds[id]) for id in sound}
    above = _above(grounds)
    ready = deque(id for id, open in waits.items() if not open)
    holds = set()
    while ready:
        holds.add(id := ready.popleft())
        for other in above[id]:
            if other in waits:
                waits[other] -= 1
                if not waits[other]:
                    ready.append(other)
    return holds


def lasts(entries: Mapping[str, Entry], id: str) -> datetime | None:
    """When an entry that holds stops to, if nobody looks at it or at what it rests on before."""
    seen, todo = {id}, [id]
    while todo:
        new = set(entries[todo.pop()].rests_on) - seen
        seen |= new
        todo += new
    return min((day for each in seen if (day := entries[each].look_again)), default=None)


def resting_on(entries: Mapping[str, Entry], id: str) -> list[str]:
    """All that would fall with an entry, in the order of the alphabet."""
    above = _above({each: dict.fromkeys(entry.rests_on) for each, entry in entries.items()})
    found: set[str] = set()
    todo = [id]
    while todo:
        new = set(above[todo.pop()]) - found
        found |= new
        todo += new
    return sorted(found - {id})


def circles(entries: Mapping[str, Entry]) -> list[str]:
    """The entries that rest on themselves, by way of others."""
    above = _above({id: dict.fromkeys(entry.rests_on) for id, entry in entries.items()})
    found = []
    for start in sorted(entries):
        seen: set[str] = set()
        todo = list(above[start])
        while todo and start not in seen:
            if (id := todo.pop()) not in seen:
                seen.add(id)
                todo += above[id]
        if start in seen:
            found.append(start)
    return found


def _above(grounds: Mapping[str, Collection[str]]) -> dict[str, list[str]]:
    found: dict[str, list[str]] = defaultdict(list)
    for id, below in grounds.items():
        for ground in below:
            found[ground].append(id)
    return found
