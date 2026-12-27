# What is measured

Whether this library is any good, by numbers where there are some, and said plainly where there are none. The first value of each is where we start from, and no success. [PLAN.md](PLAN.md) says which number stops the work.

**All values are from 27 December 2026**, from small samples, and all readers, writers and judges were language models. No person has checked them yet.

| | Question | Now |
| --- | --- | --- |
| 1 | [Does it help an agent?](#1-does-it-help-an-agent) | A stronger model yes, where the library has the answer: 20 of 23 right, against 10 from memory and 17 with a web search that was cut short. A small one got 10, against 2 and 4, but may hold back what it knows where the library has nothing. Whether that helps on balance is open |
| 2 | [Does it find the right entry?](#2-does-it-find-the-right-entry) | For 17 of 24 questions on which it was not tuned. For 5 more it is among the nearest |
| 3 | [Does it say when it has nothing?](#2-does-it-find-the-right-entry) | For 8 of 11 |
| 4 | [Is an entry right when it is written?](#3-is-an-entry-right) | Not without a second reader: 25 of 37 had a fault |
| 5 | Does it stay right? | Not known. The first look is due in March 2027 |
| 6 | Do entries contradict each other? | Not counted yet |
| 7 | [Is it worth its upkeep?](#4-is-it-worth-its-upkeep) | Not known, and doubtful until it is used |
| 8 | [What does it take to run?](#5-what-does-it-take-to-run) | Little: about 0.1 seconds and 22 MB for a question, 800 characters at the start of a prompt, and mostly under 2,500 for an answer |

## 1 Does it help an agent?

Agents sat two exams, each with nothing but what they know, with this library, and with a web search. Other agents, who had not seen the library, wrote the questions and the right answers from web pages. Most of these pages were ones that the library cites, so **this shows what the library is worth where it has the answer, and not how often it has one**. For that, see [below](#2-does-it-find-the-right-entry). Judges marked the answers without knowing where each came from.

**Right answers, of 23 questions that the library covers:**

| Model | From memory | With the library | With a web search |
| --- | --- | --- | --- |
| A stronger one | 10 | **20** | 17 |
| A small one | 2 | **10** | 4 |

**What looking up added to the conversation, in tokens for each question.** Each agent answered a whole exam of 16 or 17 questions in one go, so a single question in the middle of other work costs more:

| Model | With the library | With a web search |
| --- | --- | --- |
| A stronger one | 1,100 | 4,000 |
| A small one | 1,200 | 1,700 |

- **The comparison with the web is not fair to the web.** About three in four of the pages that these agents asked for didn't open in our set-up. They answered from the others, the titles in the search results and their memory. With all pages open, a web search would find more and cost more. So the first gate of the [plan](PLAN.md#the-order-of-work) is not decided yet.
- **The numbers of tokens are too low for the web too:** another model reads each page and passes on a short version, and its tokens aren't in there.
- **Where the library has nothing, it can make a small model silent.** The exams also had seven questions that the library doesn't cover. The stronger model got all of them right, with the library and without. The small one got six right from memory. With the library beside it, it said of all seven that it doesn't know, and for some it still gave the right answer with that remark. In eight runs in all, it kept back nearly all that it knew in three, gave the answers but doubted them in three, and was not disturbed in two. A longer text for "nothing found" that tells it to go on without the library made no difference in three runs each, so the text stayed short. This is still open.
- **Only models of one vendor** took part, and those of others are still to be tried.
- **Small numbers.** One run for each model and way in each exam. The marks were right, partly right, wrong and "does not know". In the first exam two judges gave the same one in 88 of 102 cases (kappa 0.77, where 0 is what chance would bring and 1 is full agreement); the table counts the stricter one. The second had one judge, and we left out 3 of its 16 questions here because their right answers had not been read in a source.
- The first exam used an earlier state of the tool, in which an answer without a clear hit gave titles only.
- The questions, answers and marks of the exams aren't in this repository yet, so nobody can retrace this part.

## 2 Does it find the right entry?

Agents that had not seen the library wrote questions that they would look up before a decision, in the fields that it is about. Another agent then said which entries answer each. The numbers that decide when `find` answers were chosen with the first 60 questions, and the next 51 tested them.

**The second set is less new than it looks:** 16 of its 24 questions with an answer ask for an entry that a question of the first set also asked for. For these, `find` shows the right one in 13, and for the 8 others in 4. Both sets together ask for only 17 of the 39 entries. Three of these came after the questions, and nobody has looked at which questions they help with, so they count as of no use.

| Search | Right entry shown | Only among the nearest | Something shown though the library has nothing | Shown entries that are of use |
| --- | --- | --- | --- | --- |
| **`find`, on the second set** | 17 of 24 (71%) | 5 of 24 (21%) | 3 of 11 (27%) | 28 of 67 (42%) |
| The same without the questions in the entries | 9 of 24 (38%) | 9 of 24 (38%) | 1 of 11 (9%) | 14 of 35 (40%) |
| Plain search by words (BM25), the best three | 23 of 24 (96%) | - | 11 of 11 | 49 of 153 (32%) |
| The same without the questions in the entries | 19 of 24 (79%) | - | 11 of 11 | 42 of 153 (27%) |
| **`find`, on the first set, on which it was tuned** | 16 of 21 (76%) | 3 of 21 (14%) | 5 of 29 (17%) | 26 of 63 (41%) |
| Plain search by words (BM25), the best three | 19 of 21 (90%) | - | 29 of 29 | 37 of 179 (21%) |

- **Plain search finds more, because it always shows three entries**, also when the library has nothing. `find` shows something wrong far less often, and pays for that with right entries that it doesn't show as an answer. Which of the two serves agents better has not been tested.
- **The questions that an entry carries** (`asked`) bring the right entry for 14 more of the 45 questions that have one. They also bring 25 more entries that are of no use, beside 24 more that are.
- **For 16 questions of the second set and 10 of the first, an entry helps only with a side.** They count only in the last column, where such an entry is "of use".
- **Where nothing clearly answers, it shows one of the three nearest entries as such** and names the others. We thought of that after looking at both sets, so for this column neither is a fresh test.
- **Something shown that doesn't answer** is mostly on a near subject.

Run it with `python bench/search.py`, for the first set with `--questions bench/first.json`, and with `--misses` to see each question that went wrong. A test stops a change that makes the right entries or the wrong answers of `find` more than one worse than here ([tests/limits.toml](../tests/limits.toml)).

**How often it can help somebody who asks in its fields:** 45 of the 111 questions (41%) had an answer in the library, and `find` showed it for 33 (30%). That is a first guess, because several questions ask for the same thing. The entries were first written before the questions, and corrected afterwards by their sources and not by the questions.

## 3 Is an entry right?

Every entry was written from notes that another reader had already compared with the source. Then a second reader, who had not written it, opened the source again and compared every number and statement.

| Round | Compared | Right | Wrong in at least one word | Could not be checked |
| --- | --- | --- | --- | --- |
| 1, as first written | 34 | 10 (29%) | 22 (65%) | 2 |
| 2, after corrections, and two new ones | 26 | 17 (65%) | 9 (35%) | 0 |
| 3, with one that had passed and was changed again | 10 | 5 | 5 | 0 |
| 4 | 5 | 4 | 1 | 0 |
| Three later entries, as first written | 3 | 0 | 3 | 0 |
| The same, after corrections | 3 | 2 | 1 | 0 |
| The last of them, once more | 1 | 1 | 0 | 0 |

- **What was wrong** was mostly a condition that had been dropped, a number that belonged to another case, or a title that said more than the text. Only rarely was the number itself wrong.
- **Correcting brings new mistakes.** So a corrected entry is compared again. In rounds 2 to 4, 15 of 41 comparisons still found something wrong.
- **We stopped after four rounds.** The entry that was still wrong was corrected once more and stays a [draft](../library/claims/wiki-lookup-script.md), because nobody has compared it since. The other 35 of the first 36 hold. One of them, the review, was reworded later. It was compared twice more, and the first of these looks still found three statements that said too much.
- **It is no proof that they are right.** All readers were models that read web pages through a tool that shortens them.

## 4 Is it worth its upkeep?

Not known. An entry takes tokens when it is written, when it is checked, and each time that somebody looks at it again. It spares some whenever it takes the place of a search. So an entry that nobody asks for takes more than it brings, and that is why nothing is collected in advance. What a wrong answer costs isn't in this sum, and it may well weigh more than all the rest.

For a library of your own, set three numbers against each other: what an entry takes until it is right, what a look at it takes, and what it spares for each question.

## 5 What does it take to run?

Measured in a container with four processors in the cloud, as agents get one for a single session. Only one of the processors is at work:

| What | Tokens, as characters | Time | Memory |
| --- | --- | --- | --- |
| Install it from GitHub, with nothing there before | - | 2.2 to 2.7 s | 0.6 MB of disk |
| Start Python alone, to compare | - | 0.03 s | 22 MB |
| Ask with `find` | half of the answers under 1,350, nine of ten under 2,500, the longest 2,900 | 0.1 s | 22 MB |
| Offer it over MCP | 777, once for each session | 0.1 s to start | 22 MB |
| Each question over MCP | as with `find` | 0.02 s | the same |
| Offer it in a file with instructions | 190, once for each session | - | - |
| `cited` for a repository of 175 files | a line for each entry that fell | 0.1 s | 20 MB |
| `find` in a library of 360 entries | as above | 0.3 s | 23 MB |
| `find` in a library of 1,800 entries | as above | 1.4 s | 31 MB |

**How many tokens that is depends on the model.** We counted the 111 answers to our test questions. In the public tokenizers of seven models one token is 3.6 to 4.0 characters. The models that took our tests, whose vendor publishes no tokenizer, reported about one token for 2.3 to 2.8 characters, and some 200 more for each call of a tool. `--budget` and the numbers in `--json` count one token for three bytes. That is a quarter too many for the first and about a fifth too few for the second, so an answer of at most 1,000 tokens can take 1,200. For ids, hashes, logs and tables of numbers it is far too few with all of them: 0.4 to 0.7 of what they take. Our library has hardly any, but one of your own may.

Nothing runs between two questions, unless a client keeps the MCP server open, and nothing has to be kept but the log, if you want one. `python bench/cost.py` measures time, memory and characters again.

## The tool itself

| What | How it is checked |
| --- | --- |
| Which entries hold | Against a second wording of the rule, on every library of up to three entries, and on every one of four in which none rests on itself: 69,700 in all |
| The rules for an entry | Each has a test that breaks this rule and no other |
| Whether the tests notice faults | We planted 600 faults, one at a time and chosen by chance: a comparison turned round, a condition dropped, a number one higher. The tests noticed 562 (94%), and 189 of the last 200, which we planted shortly before this version was finished. We read the others, and added tests for those that matter |
| What an agent pays before it asks anything | At most 800 characters for the tool and its use over MCP, which a test holds. With a shell, two lines in a file with instructions |
| Systems and versions | Linux and Windows, each with Python 3.11 and 3.13, on each pull request |

## What we do next with these numbers

- **Ask a person** to compare 10 entries with their sources, because the second reader and the writer are both models and may share their mistakes.
- **Count real questions.** `agent-knowledge find --log FILE` and `agent-knowledge mcp --log FILE` write down each question, what it got and its size in tokens. The log belongs to the project that asks, and stays there.
- **Repeat the web search with all pages open**, which decides the first gate, and try models of other vendors.
- **Try whether agents do better with three entries each time**, as plain search gives them.
- **Repeat the test with agents** once the library has changed much, with questions that nobody has used yet.
