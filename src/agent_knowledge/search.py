"""Finding the entries that fit a question, by its words, and saying so when none does."""

import math
import re
import unicodedata
from collections import Counter
from collections.abc import Collection, Iterable, Mapping, Sequence
from dataclasses import dataclass

from agent_knowledge.entry import Entry

K1, B = 1.2, 0.75  # the usual values of BM25
TITLE, TAG, ASKED = 3, 2, 2  # how often a word counts that stands there
# Measured, as docs/QUALITY.md says:
ENOUGH = 0.3  # how much of what a question asks one entry at least has to have, or there is no answer
NEAR = 0.6  # how much of the best score the others need
FAR = 0.1  # how much of what a question asks an entry has to have for its title to be named, if there is no answer
_SMALL = """
    a about all also am an and any are as at be been being but by ca can could did do does each for from get gets had
    has have he her how i if in into is it its just many may me more most much must my need no not of on one only or
    our own say says she should so some such than that the their them then there these they this those to too up us
    use used uses using was we were what when where which who whom whose why will with wo would you your
"""
SMALL = frozenset(re.findall(r"\w+", _SMALL))
_SHORT = re.compile(r"(?:n't|'(?:s|re|ve|ll|d|m))\b")  # as in "doesn't" and "what's"
_THOUSANDS = re.compile(r"(?<=\d),(?=\d{3}(?!\d))")
_EAST = "\u1100-\u11ff\u2e80-\ud7ff\uf900-\ufaff\U00020000-\U0003ffff"  # scripts that put no space before a Latin name


@dataclass(frozen=True)
class Hit:
    entry: Entry
    score: float
    share: float  # how much of the question it has, from 0 to 1, where a rare word counts for more


def words(text: str) -> list[str]:
    """The words of a text, without accents, short forms and endings that say nothing.  A number such as 5.6 is one."""
    signs = unicodedata.normalize("NFKD", text).casefold().replace("\u2019", "'")
    signs = "".join(sign for sign in signs if not unicodedata.combining(sign))
    signs = _THOUSANDS.sub("", _SHORT.sub("", signs))
    marks = {sign for sign in signs if unicodedata.category(sign)[0] == "M"}  # vowels in some scripts, as in Hindi
    letter = rf"(?:[^\W_{_EAST}]|[{''.join(marks)}])" if marks else rf"[^\W_{_EAST}]"
    found: list[str] = re.findall(rf"[{_EAST}]+|\d+(?:\.\d+)+|{letter}+(?:(?<=\d)\.\d+)*", signs)
    return [stem(word) for word in found if word not in SMALL]


def stem(word: str) -> str:
    """The same for one and for many of a thing.  More would join words that have nothing to do with each other."""
    if len(word) > 3 and word[-1] == "s" and word[-2] != "s" and (len(word) == 4 or word[-2] not in "ui"):
        word = word[:-1]
    if len(word) > 3 and word.endswith("ie"):
        return word[:-2] + "y"
    if len(word) > 4 and word.endswith(("che", "she", "sse", "xe", "zze")):
        return word[:-1]
    return word


def ranked(entries: Iterable[Entry], question: str, tags: Collection[str] = ()) -> list[Hit]:
    """Every entry that has a word of the question, the best first."""
    texts = {entry: _text(entry) for entry in entries if entry.status != "deprecated"}
    wanted = list(dict.fromkeys(words(question)))  # in a fixed order, so that the same question gets the same answer
    if not texts or not wanted:
        return []
    having = Counter(word for text in texts.values() for word in text)
    length = sum(map(sum, (text.values() for text in texts.values()))) / len(texts)
    rarity = {word: math.log(1 + (len(texts) - having[word] + 0.5) / (having[word] + 0.5)) for word in wanted}
    asked = math.fsum(rarity.values())
    hits = []
    for entry, text in texts.items():
        there = [word for word in wanted if word in text]
        if there and set(tags) <= set(entry.tags):
            long = K1 * (1 - B + B * sum(text.values()) / length)
            score = math.fsum(rarity[word] * text[word] * (K1 + 1) / (text[word] + long) for word in there)
            hits.append(Hit(entry, score, math.fsum(rarity[word] for word in there) / asked))
    return sorted(hits, key=lambda hit: (-hit.score, hit.entry.id))


def fitting(hits: Sequence[Hit]) -> list[Hit]:
    """Those of the ranked ones that are an answer: what has enough of the question, and what scores nearly as well."""
    best = next((hit.score for hit in hits if hit.share >= ENOUGH), math.inf)
    return [hit for hit in hits if hit.share >= ENOUGH or hit.score >= NEAR * best]


def nearest(hits: Sequence[Hit]) -> list[Hit]:
    """Those of the ranked ones that are worth a look at their titles when none is an answer."""
    return [hit for hit in hits if hit.share >= FAR]


def _text(entry: Entry) -> Mapping[str, int]:
    """How often each word counts.  The text of a review doesn't: it repeats its claims, and would crowd them out."""
    found: Counter[str] = Counter()
    body = "" if entry.type == "Review" else entry.body
    parts = ((entry.title, TITLE), (" ".join(entry.tags), TAG), (" ".join(entry.asked), ASKED), (body, 1))
    for text, weight in parts:
        for word in words(text):
            found[word] += weight
    return found
