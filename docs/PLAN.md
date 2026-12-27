# One plan for four parts

Agent Knowledge, [Agent Memory](https://github.com/Level5Factory/agent-memory), Agent Context and [Agent Cognition](https://github.com/Level5Factory/agent-cognition) help the same agents. Agent Context has nothing to use yet; the others have a first version. This page says what each one owns, what they hand to each other, and in which order Agent Knowledge is built. Any agent from any lab can use each part, with or without the others.

**State on 27 December 2026: a proposal.** Three things are given: the four are planned together, any agent from any lab can use Agent Knowledge, and each part works in a short session in the cloud without taking many tokens or much computing, with a way to move heavy work to a server or a sandbox if that is ever needed. Everything else here is our choice and open to change. Where a statement needs a source, it leads to an entry of the [library](../library/index.md), which says how it is known.

## Who owns what

| Part | Owns | Ask it |
| --- | --- | --- |
| **Knowledge** | What is true in the outside world, with its source, its limits and the day to look again. It is public | "From how many tokens on does Claude cache a prompt?" |
| **Memory** | What outlives a run of one project: what was decided, by whom and in which words, what was tried and failed, its rules. It is private | "Why did we choose this, and has it failed before?" |
| **Context** | What goes into a prompt: which pieces, in which order, within how many tokens. It keeps nothing of its own | "What does the model get to see for this step?" |
| **Cognition** | A live run: its goal, steps, limits, checks and proof | "Is it done, and how do we know?" |

**To tell where a statement belongs, ask three things in this order:**

1. Is it only about this run? Then it stays in the run: Cognition.
2. Could a stranger check it in a public source? Then it is Knowledge.
3. Everything else that should outlive the run is Memory.

How the code of a repository works stays in that repository, in its own docs or wiki. An agent that has the code [gains little from a second description](../library/claims/docs-help-when-unseen.md).

## What they hand to each other

Nobody has to import anybody. The parts meet in files of the [Open Knowledge Format](https://github.com/open-knowledge-format/open-knowledge-format) 0.3, in addresses, and in commands with an exit code.

| From | To | What |
| --- | --- | --- |
| Knowledge | Context | `find --json`: the `entries` that fit, what was `left_out` for lack of room, or else the `nearest`. Each comes with its kind, whether it holds and until when, why not, and a rough upper estimate of its tokens, and the first ones with their text. Among the first and the last, what holds comes first, and then what fits best. Beside them stand the words of the question that none of the `entries` has, if there are any, and what could not be read. Context chooses and orders. It takes an entry whole or not at all, because the doubts and limits stand in its text |
| Knowledge | Cognition | The same command, or the MCP tool `find`. The same question gets the same letters until an entry changes or its day to look again comes, so a server can cache the prompt |
| Knowledge | Memory | An address for each entry. A decision names it as its source. An address with a commit in it keeps the wording for good |
| Memory | Knowledge | A hint that something may be worth knowing for others. Never its text, because that is private |
| Cognition | Knowledge | A report when a run saw that an entry is wrong |

**From Memory to Knowledge.** Nothing is moved or copied. Whoever thinks that a remembered fact is of use to others looks it up anew in a public source, writes the entry from that source, and has it checked, as for any other. The memory may then name the entry's address as its source. If no public source shows it, it stays where it is.

**When an entry falls**, `agent-knowledge cited FOLDER` names every place in a project that cites it, or cites something that rests on it.

### What we ask of each

- **Memory:** take an `https` address of an entry as a source, as it does today with any address. Run `agent-knowledge cited` over its folder in its own reviews. Leave facts about the outside world out, or cite them.
- **Cognition:** when it comes to load knowledge from folders in this format, treat ours as one of them, pinned to a version, and pass on `x-agent-knowledge-kind` and `x-agent-knowledge-limits` with the text. Until then, the command and the MCP tool do. Its command `bench`, which compares agents on tasks with a known answer, is what we want to use to see whether knowledge helps.
- **Context:** make the last cut, and say what it needs from `find --json` that is not there. It starts no other tool: whoever runs the agent asks each one, for as much as the whole budget allows (`--budget`).

### What would be worth moving to a server or a sandbox

Of Agent Knowledge, nothing today. [A question takes about 0.1 seconds and 22 MB](QUALITY.md#5-what-does-it-take-to-run), a third of which is the start of Python. A server elsewhere would add a way over the network, a login and something to keep running, and it would save no token, because the answer is the same.

- **The heavy work is not in the tool.** Tests run on GitHub's machines already. Checking entries is the work of an agent that reads pages, and it can do that in any session, on any day, because all it needs and leaves behind is in Git.
- **What would change this:** a library of some thousand entries, where a question takes seconds because each one reads all files, or search by meaning, which needs a model. For the first, the MCP server would keep the library in memory before anything moves.
- **If the four get one common way to move work**, Agent Knowledge takes it. It needs no other one of its own: `find` is one call with text in and text out, and holds no state.

### Still open

- **Who builds a prompt within a budget.** Cognition does so today, and it is what Context is for. Proposed, and not decided: Cognition keeps a simple choice of its own, and Context is an optional part behind the same interface. For Agent Knowledge it makes no difference who calls.
- **What an answer should fit.** The other three may say for which stage of the work, role, task or situation something is meant. A fact about the outside world is the same for all of these, so `find` doesn't ask for them. If a log shows that this brings the wrong entries, it will.

## Why a library at all, and when not

What we read speaks as much against such a library as for it, so the design follows from the warnings:

| What was found | What we do |
| --- | --- |
| Instruction files in every prompt [cost a fifth more and don't clearly help](../library/claims/context-files-solve-rate.md) | Nothing is loaded by default. A project adds two lines that say when to ask |
| Knowledge helps [when the agent can't see it for itself](../library/claims/docs-help-when-unseen.md) | An entry has to pass that test: it is hard to find, spread out, or often remembered wrongly |
| Much of the gain from skills is lost [when an agent has to find them among 34,000](../library/claims/skills-found-gain.md), 30 to 76% of it in three models | Few entries, each checked. `find` says when it has nothing clear, and names what an answer leaves open |
| One [outdated document](../library/claims/outdated-document-flips.md) turns right answers wrong | Each entry has a day to look again. After it, it no longer holds, and all that rests on it doesn't either |
| Models [misread the day on which a page was collected](../library/claims/collection-date-misleads.md) | The tool works out whether an entry holds, and says so in words. The day of reading is only shown on demand |
| Cited pages [often don't support the statement](../library/claims/cited-links-support.md) | A second reader opens the source and compares each number before an entry counts |
| A wiki that a model compiles [cost far more than plain retrieval](../library/claims/compiled-wiki-cost.md) | Nothing is compiled in bulk. An entry is written when somebody had to look something up anyway |

**What nobody seems to have measured**, as far as our searches show: whether a small checked library shared by several projects beats each agent searching the web by itself, how many of its entries are wrong or outdated over months, and whether the use pays for the upkeep. We count all three from the first entry on. That is how this project could add to what is known. [QUALITY.md](QUALITY.md) says what has come out so far.

## The order of work

Each phase has a gate. If it isn't passed, we stop there and say so, instead of building the next.

| Phase | What a project can do afterwards | Gate to the next |
| --- | --- | --- |
| **1 A library that can be asked** (this version) | Ask by command, MCP or plain files; cite an entry; hear when it falls | Where the library has the answer, agents are right at least as often as with a web search, for fewer tokens |
| **2 In use** | Read one shared entry where several repositories repeat the same fact today | Within 60 days after the first project has added the two lines, at least two projects have together asked 20 real questions, and at least a quarter found an answer. Their logs (`--log`) count that |
| **3 Kept true** | Rely on it over months, with a count of what was wrong | Of 20 entries drawn by chance, at most one is wrong. Upkeep takes fewer tokens than the lookups save |
| **4 Only what the numbers ask for** | | |

Phase 4 holds what others have and we don't build before a number calls for it: search by meaning (once keyword search misses too many real questions), a watch on whether sources changed, anchors to the exact passage, private libraries in the same format, and drafts written from a project's log of open questions.

Phase 2 shows whether anybody asks, and only phase 3 whether it pays.

**The stop rule:** if phase 2 fails, no more entries are written. The useful ones move to where they are used, and the repository says that it is closed.

## What we assume, and what would show us wrong

| Assumption | It is wrong if |
| --- | --- |
| The projects look up the same facts often enough | In 60 days fewer than a quarter of real questions find an answer. A first count found 13 of 230 outside addresses cited in two or more of our seven public repositories, and one of them in five, which is little |
| Questions written down with an entry help to find it | The search finds as much without them |
| 90, 180 and 365 days are good spans for facts that change fast, at a medium pace or slowly | Checks find more than one wrong entry in ten before its day, or none at all in many |
| A second reader that is a model finds most mistakes | A person who checks a sample finds more than one wrong in ten |
