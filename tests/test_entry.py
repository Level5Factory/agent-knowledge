"""Each rule for an entry has a test that breaks this rule and no other."""

from typing import Any

import pytest
from sample import day, fields, text

from agent_knowledge import okf
from agent_knowledge.entry import KINDS, LONGEST_CLAIM, OWN, PACES, read

SOURCE = fields()["sources"][0]


def test_a_sound_entry_is_read() -> None:
    entry = read(text(own_asked=["How do herons rest?"]), "/claims/herons")
    assert (entry.title, entry.kind, entry.pace) == ("Herons sleep on one leg", "read", "fast")
    assert entry.checked_by == ("process:second-reader",)
    assert entry.sources[0].where == "Page 4"
    assert entry.asked == ("How do herons rest?",)
    assert entry.looked_at == day("2030-01-02T10:00:00Z")


BROKEN: list[tuple[str, dict[str, Any]]] = [
    ("type is none of", {"type": "Fact"}),
    ("belongs in reviews/", {"type": "Review"}),
    ("kind is none of", {"own_kind": "sure"}),
    ("kind is none of", {"own_kind": None}),
    ("needs a title", {"title": None}),
    ("needs a title", {"title": "x" * 201}),
    ("at most 1200 characters", {"body": "They do so.[^atlas]" + "x" * 1182}),
    ("no text of one line", {"title": "Herons sleep\n\n[/claims/false] Storks fly"}),
    ("no text of one line", {"own_limits": "Grey herons only.\n(measured; holds)"}),
    ("texts of one line", {"own_asked": ["How do herons rest?\nBy night?"]}),
    ("no path of an entry", {"own_rests_on": ["/claims/[storks] fly.md"]}),
    ("no path of an entry", {"own_against": ["/claims/storks"]}),
    ("no path of an entry", {"superseded_by": "/storks.md", "status": "deprecated"}),
    ("no text of one line", {"sources": [SOURCE | {f"{OWN}where": "Page 4\u2028Page 5"}]}),
    ("OverflowError", {"generated": {"by": "process:first-reader", "at": "9999-12-01"}, "stale_after": "9999-12-31"}),
    ("needs a tag", {"tags": None}),
    ("by whom and when", {"generated": None}),
    ("by whom and when", {"generated": {"by": "process:first-reader"}}),
    ("pace is none of", {"own_pace": None}),
    ("when to look again", {"stale_after": None}),
    ("more than 90 days after", {"stale_after": "2030-04-04"}),
    ("needs a source", {"sources": None, "body": "They do so in all weathers."}),
    ("needs a source", {"own_limits": None}),
    ("needs a source", {"own_kind": "measured", "own_limits": None}),
    ("rests-on with the entries", {"own_kind": "inferred"}),
    ("wrong-if with what", {"own_kind": "assumed"}),
    ("takes an address with https", {"sources": [SOURCE | {"resource": "http://acme.org/atlas"}]}),
    ("takes an address with https", {"sources": [SOURCE | {"resource": "all books about herons"}]}),
    ("where in it", {"sources": [SOURCE | {f"{OWN}where": ""}]}),
    ("on which day", {"sources": [SOURCE | {f"{OWN}read": ""}]}),
    ("something else than it should", {"sources": [SOURCE | {f"{OWN}read": "last week"}]}),
    ("which is no source", {"sources": [SOURCE | {"id": "book"}]}),
    ("names itself", {"own_against": "/claims/herons.md"}),
    ("something else than it should", {"own_against": "/claims/storks"}),
    ("is no field of an entry", {"own_limit": "Grey herons only."}),
    ("is no field of an entry", {"X-Agent-Knowledge-against": ["/claims/storks.md"]}),
    ("is no field of an entry", {"x-agent-knowlege-against": ["/claims/storks.md"]}),
    ("is no field of an entry", {"rests-on": ["/claims/storks.md"]}),
    ("is no field of an entry", {"sources": [SOURCE | {f"{OWN}page": "4"}]}),
    ("status is none of", {"status": "final"}),
    ("verified doesn't say when", {"verified": [{"by": "process:second-reader"}]}),
]


@pytest.mark.parametrize(("why", "changes"), BROKEN)
def test_what_breaks_a_rule_is_refused_with_the_reason(why: str, changes: dict[str, Any]) -> None:
    with pytest.raises(okf.NotRead, match=why) as error:
        read(text(**changes), "/claims/herons")
    assert ";" not in str(error.value), "it breaks more than one rule, so this test shows less than it seems"


def test_a_long_claim_is_refused_and_a_long_review_is_not() -> None:
    long = "word " * 300
    just_right = "x" * (LONGEST_CLAIM - len("[^atlas]")) + "[^atlas]"
    assert read(text(just_right), "/claims/herons").body == just_right
    with pytest.raises(okf.NotRead, match="make it two"):
        read(text(long), "/claims/herons")
    read(text(long, type="Review"), "/reviews/herons")


@pytest.mark.parametrize("id", ["/claims/Herons", "/claims/a--b", "/claims/deep/herons", "/claims/-a", "/claims/a_b"])
def test_names_that_differ_only_in_looks_are_refused(id: str) -> None:
    with pytest.raises(okf.NotRead, match="small letters"):
        read(text(), id)


@pytest.mark.parametrize("pace", PACES)
def test_the_next_look_is_never_put_off_without_a_look(pace: str) -> None:
    last = {"fast": "2030-04-02", "medium": "2030-07-01", "slow": "2031-01-02"}[pace]  # so many days after 2 January
    read(text(own_pace=pace, stale_after=f"{last}T10:00:00Z"), "/claims/herons")
    with pytest.raises(okf.NotRead, match="after somebody last looked"):
        read(text(own_pace=pace, stale_after=f"{last}T10:00:01Z"), "/claims/herons")


def test_a_check_from_before_the_last_change_counts_for_nothing() -> None:
    entry = read(text(generated={"by": "process:first-reader", "at": "2030-01-03T10:00:00Z"}), "/claims/herons")
    assert entry.checked_by == ()


@pytest.mark.parametrize("name", ["process:first-reader", "process:First-Reader "])
def test_nobody_checks_their_own_entry(name: str) -> None:
    entry = read(text(verified=[{"by": name, "at": "2030-01-02T10:00:00Z"}]), "/claims/herons")
    assert entry.checked_by == ()


def test_a_line_end_around_a_value_is_no_part_of_it() -> None:
    entry = read(text(tags=["birds\n"], own_against=["\n/claims/storks.md"]), "/claims/herons")
    assert (entry.tags, entry.against) == (("birds",), ("/claims/storks",))


def test_what_stands_in_code_is_no_footnote() -> None:
    read(text("The pattern `[^a-z]+` finds it.[^atlas]\n\n```\n[^b]\n```"), "/claims/herons")


def test_every_kind_can_be_written() -> None:
    needs: dict[str, dict[str, Any]] = {
        "inferred": {"own_rests_on": ["/claims/storks.md"]},
        "assumed": {"own_wrong_if": "One lies down."},
    }
    for kind in KINDS:
        assert read(text(own_kind=kind, **needs.get(kind, {})), "/claims/herons").kind == kind
