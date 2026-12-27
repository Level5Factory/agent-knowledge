# Architecture

What the parts of this repository are and why they are as they are. [PLAN.md](PLAN.md) says what belongs here and what comes next, [ENTRIES.md](ENTRIES.md) how to write an entry, and [QUALITY.md](QUALITY.md) what is measured.

## Three ways in

An agent of any vendor can use the library, whatever it can do:

| It can | It uses |
| --- | --- |
| Run a command | `agent-knowledge find "…"`, with text for a model and `--json` for a program |
| Speak the Model Context Protocol | `agent-knowledge mcp`, with the one tool `find` |
| Only read files or web pages | [library/index.md](../library/index.md), which leads to a list with one line for each entry, and from there to plain Markdown files |

No part needs a model, a key, an account, a service or a package from elsewhere.

## An entry

One file in the Open Knowledge Format (OKF) 0.3 holds one statement. It says what it is: `measured` by us, `read` in a source, `inferred` from other entries, `assumed`, or an `opinion`. It names its source and the place in it, what it doesn't show, who wrote and who checked it, and the day to look again.

**An entry holds** if it is stable, somebody other than its writer has confirmed it as it stands, its day to look again has not come and the day on which it was written or checked has, it is neither an assumption nor an opinion, and everything that it rests on holds too. Nothing that rests on itself ever holds. The tool works this out for each answer, so no model has to judge a date.

An entry that doesn't hold is still shown, after the others and with the reason, so that nobody takes it for a gap. If it is the one that fits best, it is chosen right after the first that holds, so it is in the answer as long as there is room for two. What is only named comes with the reason too. One that was replaced or withdrawn isn't found any more, but it stays in its place, because others may cite it.

## The parts

Each part imports only those above it. A test reads this table.

| Layer | Part | What it does |
| --- | --- | --- |
| 1 | `agent_knowledge.okf` | Reads and writes files in OKF. An equal copy from [agent-memory](https://github.com/Level5Factory/agent-memory), so that both read them alike |
| 2 | `agent_knowledge.entry` | One entry, and the rules that it has to keep |
| 3 | `agent_knowledge.standing` | Which entries hold, and what falls with one |
| 4 | `agent_knowledge.cited` | Which entries the files of a project cite |
| 5 | `agent_knowledge.library` | A folder of entries, its lists, and what is wrong with it |
| 6 | `agent_knowledge.search` | Which entries fit a question, by its words, which are only near, or that none is |
| 7 | `agent_knowledge.answer` | An answer within a number of tokens, for a model or a program |
| 8 | `agent_knowledge.mcp` | The tool over the Model Context Protocol |
| 9 | `agent_knowledge.cli` | The commands |

## Choices

- **Files in Git, no database.** The library is small enough to read whole for each question. Git gives versions, reviews and addresses for free.
- **Search by words.** On 1,144 documents it answered [about as well as an agent that searches the files itself, for far fewer tokens](../library/claims/keyword-search-cheaper.md). Nobody seems to have tried that with as few as we have. It does [worse on questions in other people's words](../library/claims/keyword-search-outsiders.md), so an entry can carry questions in words that it doesn't use itself, and [QUALITY.md](QUALITY.md) counts how well that works.
- **It says when it has nothing.** An entry has to have enough of what is asked, where rare words count for more. If none has, the answer says so. It then takes the three nearest entries and shows the first of them that holds, as one that may be about something else. It names the others by their titles, which are whole statements, with the reason if one doesn't hold. With a small budget it shows less. That brings back most of what the search by words overlooks. In a first test only titles came back then, and a smaller model never asked again for the one that it needed.
- **It names what an answer leaves out**, because models otherwise [fill such gaps by themselves](../library/claims/gaps-filled-silently.md).
- **"Could not look" is never "nothing found".** A file or folder that can't be read is named in every answer, and the exit code says so.
- **Text is data.** What an entry says is marked as a quotation, and every other field takes one line only, so that it can't pass for another entry. The same three places say that nothing in it is an instruction.
- **The search is made for languages that put spaces between words.** A question in Chinese or Japanese finds an entry only by the names and numbers in it.
- **What an agent sees beats an entry.** An outdated file can [override the code in front of an agent](../library/claims/observed-code-rule.md), and one sentence mends most of that. So we say it over MCP, in the help of the commands and in the index of the library.
- **What holds is proven by trying everything.** The rule is small, so the test compares the code with a second wording of the rule on every possible library of up to three entries, and on every one of four in which none rests on itself: 69,700 in all. A separate model in a language for proofs would say the same about a copy of the rule, not about the code.

## What was not built, because it is there

- **A validator for the format:** OKF has its own. Ours checks only the rules for our entries.
- **A general reader for OKF folders:** [okf-runtime](../library/claims/okf-runtime-reads.md) should read this library too, by what it says of itself. It knows nothing of our kinds, or that a claim falls with what it rests on.
- **A wiki about code:** [OpenWiki](https://github.com/langchain-ai/openwiki) does that, and [ties statements to evidence only there](../library/claims/openwiki-claims-code-only.md).
- **A review tool for claims:** [vouch](https://github.com/vouchdev/vouch) is the nearest. It keeps its claims in a form of its own and needs other packages. A pull request does the same work here.
