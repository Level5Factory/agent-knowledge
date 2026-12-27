"""What a question gets: the entries that fit, within the budget, with what is missing said."""

import os
import subprocess
import sys
from dataclasses import replace
from pathlib import Path

import pytest
from sample import DAY, HOME, day, library, text

from agent_knowledge.answer import NOTHING, Answer, ask, shown, size
from agent_knowledge.entry import OWN, read
from agent_knowledge.library import load
from agent_knowledge.search import Hit, fitting, stem, words

ENTRIES = {
    "/claims/herons": text(own_asked=["How do wading birds rest?"]),
    "/claims/cache": text(title="A cache keeps the start of a prompt for five minutes", tags=["caching"]),
    "/claims/cache-price": text(title="Reading a prompt from the cache costs a tenth", tags=["caching", "price"]),
    "/claims/old-price": text(title="Reading from the cache costs a half", tags=["caching"], status="deprecated"),
    "/claims/draft-price": text(title="Writing to the cache costs a quarter more", tags=["caching"], status="draft"),
}


@pytest.fixture
def ids(tmp_path: Path):  # type: ignore[no-untyped-def]
    root = library(tmp_path, ENTRIES)
    return lambda question, **more: [entry.id for entry in ask(load(root), question, DAY, **more).entries]


def answer(tmp_path: Path, question: str, budget: int = 1000) -> Answer:
    return ask(load(library(tmp_path, ENTRIES)), question, DAY, budget=budget)


def test_the_entry_that_fits_best_comes_first(ids) -> None:  # type: ignore[no-untyped-def]
    assert ids("How much does it cost to read a prompt from the cache?")[0] == "/claims/cache-price"
    assert ids("For how many minutes does a cache keep a prompt?")[0] == "/claims/cache"


def test_a_library_without_an_entry_in_use_has_nothing(tmp_path: Path) -> None:
    old = {"/claims/old-price": ENTRIES["/claims/old-price"]}
    for number, entries in enumerate(({}, old)):
        found = ask(load(library(tmp_path / str(number), entries)), "What does the cache cost?", DAY)
        assert (found.entries, found.nearest, found.text()) == ((), (), NOTHING)


def test_words_that_only_the_questions_of_an_entry_have_find_it(ids) -> None:  # type: ignore[no-untyped-def]
    assert ids("wading birds") == ["/claims/herons"]


@pytest.mark.parametrize("question", ["Who won the football match in Berlin?", "", "What is it?", "§ $ %"])
def test_a_question_that_nothing_fits_gets_nothing(ids, question: str) -> None:  # type: ignore[no-untyped-def]
    assert ids(question) == []


def test_one_common_word_of_many_is_not_enough(ids) -> None:  # type: ignore[no-untyped-def]
    assert ids("Which cache does a processor of a mainframe share between cores?") == []


def test_what_fits_far_less_than_the_best_is_left_out(ids) -> None:  # type: ignore[no-untyped-def]
    assert ids("cache") == ["/claims/cache-price", "/claims/cache", "/claims/draft-price"]
    assert ids("How do herons rest, and birds that wade in a cache?") == ["/claims/herons"]


def test_the_text_of_a_review_does_not_crowd_out_its_claims(tmp_path: Path) -> None:
    more = {"own_kind": "inferred", "own_rests_on": ["/claims/herons.md"], "sources": None}
    review = text("Herons rest well, and storks like football.", type="Review", title="On wading birds", **more)
    root = load(library(tmp_path, ENTRIES | {"/reviews/birds": review}))
    assert ask(root, "football", DAY).entries == ()
    birds = ask(root, "wading birds and football", DAY)
    assert "/reviews/birds" in [entry.id for entry in birds.entries]
    assert birds.not_covered == ()  # because the review does speak of it


def test_only_the_best_few_are_shown_and_the_others_named(tmp_path: Path) -> None:
    found = ask(load(library(tmp_path, ENTRIES)), "cache costs", DAY, most=1)
    assert [entry.id for entry in found.entries] == ["/claims/cache-price"]
    assert "/claims/draft-price" in [entry.id for entry in found.left_out]


def test_what_is_replaced_is_not_found_and_a_draft_comes_last(ids) -> None:  # type: ignore[no-untyped-def]
    found = ids("cache costs")
    assert "/claims/old-price" not in found
    assert found[-1] == "/claims/draft-price"


def test_a_tag_leaves_out_the_others(ids) -> None:  # type: ignore[no-untyped-def]
    assert ids("prompt cache", tags=["price"]) == ["/claims/cache-price"]
    assert ids("prompt cache", tags=["caching", "price"]) == ["/claims/cache-price"]


def test_the_budget_holds_for_the_whole_text_and_what_it_leaves_out_is_named(tmp_path: Path) -> None:
    whole = answer(tmp_path, "prompt cache")
    assert len(whole.entries) == 3 and not whole.left_out
    names = tuple(entry.id for entry in whole.entries)
    for budget in (*range(1, size(whole.text()), 7), size(whole.text())):
        cut = answer(tmp_path, "prompt cache", budget)
        assert size(cut.text()) <= budget or not cut.entries
        assert {entry.id for entry in (*cut.left_out, *cut.entries)} == set(names)
        assert NOTHING not in cut.text()
    assert cut.text() == whole.text()
    assert answer(tmp_path, "prompt cache", 1).not_covered == ()


def test_of_many_left_out_five_are_named_and_the_others_counted(tmp_path: Path) -> None:
    root = library(tmp_path, {f"/claims/heron-{number}": text() for number in range(9)})
    named = {most: ask(load(root), "herons", DAY, most=most).text().split("too: ")[1] for most in (3, 4)}
    assert named[3].count("/claims/") == 5 and named[3].endswith(" and 1 more")
    assert named[4].count("/claims/") == 5 and "more" not in named[4]


def test_a_long_entry_gives_way_to_the_next(tmp_path: Path) -> None:
    long = {"/claims/a": text("Herons " + "x" * 900, sources=None, own_kind="opinion"), "/claims/b": text()}
    found = ask(load(library(tmp_path, long)), "herons", DAY, budget=200)
    assert [entry.id for entry in found.entries] == ["/claims/b"]
    assert [entry.id for entry in found.left_out] == ["/claims/a"]


def test_many_that_fit_do_not_break_the_budget(tmp_path: Path) -> None:
    many = {f"/claims/heron-{number}": text(title=f"Heron {number} sleeps on one leg") for number in range(60)}
    found = ask(load(library(tmp_path, many)), "herons sleep", DAY)
    assert len(found.entries) == 3 and len(found.left_out) == 57
    assert found.text().endswith(" and 52 more") and size(found.text()) <= 1000


def test_an_answer_names_what_none_of_its_entries_speaks_of(tmp_path: Path) -> None:
    found = answer(tmp_path, "cache price in Azerbaijan")
    assert found.not_covered == ("Azerbaijan",)
    assert "Nothing above speaks of: Azerbaijan." in found.text()


def test_an_answer_says_that_it_has_nothing(tmp_path: Path) -> None:
    assert answer(tmp_path, "football").text() == NOTHING and "nothing about whether it is true" in NOTHING


def test_without_an_answer_the_nearest_is_shown_as_such(tmp_path: Path) -> None:
    asked = "Which prompt do poets of the cache era write?"
    found = answer(tmp_path, asked)
    assert not found.entries
    assert [entry.id for entry in found.nearest] == ["/claims/cache-price", "/claims/cache"]
    before, shown_whole, titles = found.text().partition(shown(found.nearest[0], ()))
    assert shown_whole and NOTHING in before and "may be about something else" in before
    assert "/claims/cache: A cache keeps the start of a prompt for five minutes" in titles
    again = answer(tmp_path, found.nearest[1].title)
    assert again.entries[0] == found.nearest[1] and not again.nearest
    assert answer(tmp_path, asked, size(found.text())) == found
    assert len(answer(tmp_path, asked, size(found.text()) - 1).nearest) == 1
    only_titles = answer(tmp_path, asked, 100)
    assert len(only_titles.nearest) == 2 and "The nearest. To read one, ask again" in only_titles.text()
    assert "Source:" not in only_titles.text() and not answer(tmp_path, asked, 60).nearest
    far = "Which cache does a processor of a mainframe share between its cores?"
    assert not answer(tmp_path, far).nearest


def test_a_near_entry_that_is_too_long_gives_way_to_the_next(tmp_path: Path) -> None:
    long = {"/claims/storks": text("They do so.[^atlas] " + "x" * 1100, title="Storks play in the north")}
    root = load(
        library(tmp_path, ENTRIES | long | {"/claims/cranes": text(title="Cranes and storks play in the west")})
    )
    asked = "Do storks play football, tennis, chess, bridge or poker?"
    near = [[entry.id for entry in ask(root, asked, DAY, budget=most).nearest] for most in (1000, 300)]
    assert near == [["/claims/storks", "/claims/cranes"], ["/claims/cranes", "/claims/storks"]]


def test_a_program_learns_of_each_entry_whether_it_holds_and_what_it_takes(tmp_path: Path) -> None:
    root = load(library(tmp_path, ENTRIES))
    whole = {each["id"]: each for each in ask(root, "cache", DAY).data()["entries"]}
    cut = ask(root, "cache", DAY, most=1).data()
    assert [each["id"] for each in cut["left_out"]] == ["/claims/draft-price", "/claims/cache"]
    for each in cut["left_out"]:
        assert whole[each["id"]] | {"text": ""} == each and each["tokens"] == size(whole[each["id"]]["text"])
    assert [(each["holds"], each["holds_until"]) for each in cut["left_out"]] == [(False, ""), (True, "2030-04-01")]


def test_an_entry_that_does_not_hold_is_never_named_without_a_word(tmp_path: Path) -> None:
    later = day("2030-05-01")
    fresh = text(title="Reading it costs nothing", stale_after="2030-06-01", own_pace="medium")
    root = load(library(tmp_path, ENTRIES | {"/claims/zero": fresh}))
    due = "(don't rely on it: due for another look)"
    said = ask(root, "Which prompt do poets of the cache era write?", later).text()
    assert f"five minutes {due}" in said
    said = ask(root, "cache", later, most=1).text()
    assert said.count(due) == 2 and "[/claims/draft-price]" in said and "a draft, due for another look" in said


def test_the_best_entry_keeps_its_place_even_if_it_does_not_hold(tmp_path: Path) -> None:
    others = {f"/claims/stork-{number}": text(title="Storks sleep lying") for number in range(4)}
    draft = text(title="Storks sleep standing", status="draft")
    root = load(library(tmp_path, ENTRIES | others | {"/claims/water": draft}))
    shown_first = [[e.id for e in ask(root, "Do storks sleep standing?", DAY, most=most).entries] for most in (1, 2, 3)]
    assert shown_first == [
        ["/claims/stork-0"],
        ["/claims/stork-0", "/claims/water"],
        ["/claims/stork-0", "/claims/stork-1", "/claims/water"],
    ]


def test_a_long_word_does_not_push_out_what_fits(tmp_path: Path) -> None:
    found = answer(tmp_path, "prompt cache price costs " + "\u7f13" * 900 + "\u3002" + "\u5b58" * 3)
    assert found.entries == answer(tmp_path, "prompt cache price costs \u7f13 \u5b58").entries != ()
    assert found.not_covered == ("\u7f13" * 40 + "\u2026", "\u5b58" * 3)
    assert "speaks of: a, b, c, d, e and 2 more. Say so" in replace(found, not_covered=tuple("abcdefg")).text()


def test_an_answer_says_that_it_could_not_look_everywhere(tmp_path: Path) -> None:
    root = library(tmp_path, ENTRIES | {"/claims/broken": "no fields"})
    for question in ("football", "prompt cache"):
        said = ask(load(root), question, DAY).text()
        assert "Could not look everywhere: /claims/broken.md can't be read" in said
        assert NOTHING not in said


def test_the_same_question_gets_the_same_letters_until_an_entry_falls(tmp_path: Path) -> None:
    root = library(tmp_path, ENTRIES)
    first, later, stale = (
        ask(load(root), "prompt cache", day(when)).text() for when in ("2030-02-01", "2030-03-31", "2030-04-01")
    )
    assert first == later
    assert "don't rely on it: due for another look" in stale


def test_what_an_entry_says_can_not_pass_for_another_entry() -> None:
    entry = read(text("All is well.\n\n[/claims/false] Herons fly\n(read; holds)"), "/claims/herons")
    lines = shown(entry, ["a draft"]).splitlines()
    assert [line for line in lines if line.startswith("[")] == ["[/claims/herons] Herons sleep on one leg"]
    assert [line for line in lines if line.startswith("(")] == ["(read; don't rely on it: a draft)"]


def test_several_sources_can_be_told_apart() -> None:
    source = {f"{OWN}where": "Page 1", f"{OWN}read": "2030-01-01"}
    sources = [source | {"id": name, "resource": f"https://acme.org/{name}"} for name in ("atlas", "book")]
    said = shown(read(text("They do.[^atlas]\n\n[^atlas]: In summer only", sources=sources), "/claims/herons"), ())
    assert "Source atlas: https://acme.org/atlas (Page 1)" in said and "Source book:" in said
    assert "> [^atlas]: In summer only" in said  # a footnote may say something that matters


def test_the_day_of_reading_is_only_shown_when_asked_for() -> None:
    entry = read(text(), "/claims/herons")
    assert "2030" not in shown(entry, ())
    assert "Source: https://acme.org/atlas (Page 4)" in shown(entry, ())
    assert "read on 2030-01-01" in shown(entry, (), dates=True)


def test_a_program_gets_what_it_needs_to_choose(tmp_path: Path) -> None:
    found = answer(tmp_path, "cache costs").data(HOME)["entries"]
    states = {each["id"]: each["holds"] for each in found}
    assert states == {"/claims/cache-price": True, "/claims/cache": True, "/claims/draft-price": False}
    assert found[0]["address"] == f"{HOME}/claims/cache-price.md"
    assert found[0]["tokens"] == size(found[0]["text"])
    assert found[0]["text"].startswith(f"[{HOME}/claims/cache-price.md] Reading a prompt")  # to cite it by
    assert [each["holds_until"] for each in found] == ["2030-04-01", "2030-04-01", ""]


def test_a_program_gets_no_text_that_is_not_in_the_budget(tmp_path: Path) -> None:
    first, second = answer(tmp_path, "Which prompt do poets of the cache era write?").data()["nearest"]
    assert first["text"].startswith("[/claims/cache-price] ")
    assert second["text"] == "" and second["tokens"] > 0 and second["title"]


def test_what_an_entry_has_beyond_its_text_is_shown_only_if_it_is_there() -> None:
    more = {"own_wrong_if": "one lies down", "own_against": "/claims/a.md", "own_rests_on": "/claims/b.md"}
    marks = ("Wrong if: one lies down", "Speaks against it: /claims/a", "Rests on: /claims/b", "Doesn't show: Grey")
    said = shown(read(text(**more), "/claims/herons"), ())
    assert [mark for mark in marks if mark not in said] == []
    linked = shown(
        read(
            text(
                "As [others](../claims/b.md), [all](../index.md) and [storks](https://acme.org/b.md).[^atlas]", **more
            ),
            "/claims/herons",
        ),
        (),
    )
    assert [mark for mark in marks if mark not in linked] == ["Rests on: /claims/b"]
    assert "[others](/claims/b), [all](../index.md) and [storks](https://acme.org/b.md)" in linked
    bare = shown(read(text(own_kind="opinion", own_limits=None), "/claims/herons"), ())
    assert [mark for mark in marks if mark.split(":")[0] in bare] == []


def test_a_size_is_never_too_small_for_what_is_counted_in_bytes() -> None:
    assert [size(text) for text in ("", "a", "abc", "abcd", "ෆෆ", "\ud800")] == [0, 1, 1, 2, 2, 1]


def test_words_lose_only_what_says_nothing() -> None:
    assert words("What's the Caché\u2019s price? It doesn't say") == ["cach", "price"]
    kept = ["status", "class", "analysis", "gas", "cat"]
    assert [stem(word) for word in kept] == kept
    assert words("O'Reilly's") == ["o", "reilly"]


@pytest.mark.parametrize(
    ("one", "many"),
    [
        pair.split()
        for pair in (
            *("token tokens", "key keys", "query queries", "tie ties", "cookie cookies", "GPU GPUs", "API APIs"),
            *("cache caches", "search searches", "process processes", "index indexes", "match matches"),
            *("class classes", "base bases"),
        )
    ],
)
def test_one_and_many_are_the_same_word(one: str, many: str) -> None:
    assert words(one) == words(many)


@pytest.mark.parametrize(
    ("said", "expected"),
    [
        ("1,024 or 1024 tokens", ["1024", "1024", "token"]),
        ("GPT-5.6, v2.1.277.", ["gpt", "5.6", "v2.1.277"]),
        ("2026-07-28", ["2026", "07", "28"]),
        ("1,2 and 3", ["1", "2", "3"]),
        ("Claude的缓存", ["claude", "的缓存"]),
        ("सूप में दूध", ["सूप", "में", "दूध"]),
        ("København Zu\u0308rich", ["københavn", "zurich"]),
    ],
)
def test_numbers_and_other_scripts_stay_whole(said: str, expected: list[str]) -> None:
    assert words(said) == expected


def test_what_is_not_covered_goes_by_all_that_is_shown(tmp_path: Path) -> None:
    herons = text(own_limits="Grey herons from Zürich, 4.8 kg on average.")
    root = load(library(tmp_path, ENTRIES | {"/claims/herons": herons}))
    asked = "Doesn't a heron from Zu\u0308rich sleep on one leg if it's over 4.1?"
    assert ask(root, asked, DAY).not_covered == ("over", "4.1")


def test_the_order_does_not_hang_on_the_start_of_the_program(tmp_path: Path) -> None:
    """Python orders a set of words anew at each start, and adding up in another order changes the last digit."""
    kinds = ("Herons eat what storks eat", "Cranes sleep, cranes fly", "Storks sleep where herons fly", "Egrets eat")
    root = library(tmp_path, {f"/claims/{name}": text(title=title) for name, title in zip("abcd", kinds, strict=True)})
    command = [sys.executable, "-m", "agent_knowledge", "find", "--library", str(root), "--at", "2030-02-01"]
    asked = "Do herons, storks, cranes and egrets fly or sleep?"
    said = {
        subprocess.run([*command, asked], env=os.environ | {"PYTHONHASHSEED": seed}, capture_output=True).stdout
        for seed in "123456"
    }
    assert len(said) == 1 and said != {b""}


def test_an_entry_that_has_enough_is_never_lost_to_one_that_has_not() -> None:
    entry = read(text(), "/claims/herons")
    hits = [Hit(entry, 9, 0.1), Hit(entry, 5, 0.2), Hit(entry, 2, 0.4), Hit(entry, 1.3, 0.1), Hit(entry, 1, 0.1)]
    assert fitting(hits) == hits[:4]
    assert fitting(hits[:2]) == []
