# One plan for four parts

Agent Knowledge, [Agent Memory](https://github.com/Level5Factory/agent-memory), Agent Context and [Agent Cognition](https://github.com/Level5Factory/agent-cognition) help the same agents. Agent Context has nothing to use yet; the others have a first version. This page says what each one owns, what they hand to each other, and in which order Agent Knowledge is built.

**State on 27 December 2026: a proposal.** Five things are given:

- The four are planned together, and any agent from any lab can use Agent Knowledge.
- Agent Knowledge is a product of its own. Everything in it works without the other three.
- It holds what is known in an organization and its projects, and not only what everybody may read.
- It is to have an ontology: defined kinds of things, and defined relations between them.
- Each part works in a short session in the cloud without taking many tokens or much computing, with a way to move heavy work to a server or a sandbox if that is ever needed.

Everything else here is our choice and open to change. Where a statement needs a source, it leads to an entry of the [library](../library/index.md), which says how it is known. The first version, which is here, does the first two and the last. Still to be built are the third, [libraries of your own](#a-tool-and-its-libraries) that can hold confidential things, and the fourth, [the ontology](ONTOLOGY.md).

## Who owns what

| Part | Owns | Ask it |
| --- | --- | --- |
| **Knowledge** | How something is now and what a word means, kept up to date: each statement with its source, its limits and the day to look again | "From how many tokens on does Claude cache a prompt?" "Which service sends our invoices, and who looks after it?" |
| **Memory** | What happened and what came of it: what was decided, by whom and in which words, what was tried and failed, and the rules that follow | "Why did we choose this, and has it failed before?" |
| **Context** | What goes into a prompt: which pieces, in which order, within how many tokens. It keeps nothing of its own | "What does the model get to see for this step?" |
| **Cognition** | A live run: its goal, steps, limits, checks and proof | "Is it done, and how do we know?" |

**To tell where a statement belongs, ask three things in this order:**

1. Is it only about this run? Then it stays in the run: Cognition.
2. Does it tell what was decided, tried or failed, or a rule that came of that? Then it is Memory.
3. Does it say how something is now, or what a word means, so that somebody has to keep it up to date? Then it is Knowledge.

A note that holds both is split. An invented example: "We moved the invoices to the new service in May, because the old one lost some" becomes a decision in Memory, and in Knowledge the statement which service sends the invoices.

**This border is a proposal, and still to be decided.** The other one that we looked at: Knowledge is what a stranger can check in a public source, and Memory is all the rest. Both were tried on 20 invented notes, by two readers each. The other border was a little easier to apply, with readers unsure about 6 notes instead of 8. But it put 7 facts that go out of date, such as the limit of a service of one's own, into a memory, which records what was and has nobody look again. That speaks for the border above.

How the code of a repository works stays in that repository, in its own docs or wiki. An agent that has the code [gains little from a second description](../library/claims/docs-help-when-unseen.md).

## A tool and its libraries

The tool is the same for every library. Being public is a property of a library, not of the tool.

| | The library in this repository | A library of your own |
| --- | --- | --- |
| Holds | Facts about agents, models and their tools that many projects need | How things are in your organization and your projects: services, repositories, teams, limits, and what your words mean |
| Read by | Everybody; it comes with the tool | Whoever may read the folder or the repository that it lies in |
| Its sources | Public pages that a stranger can open | Also what only you can open |
| May rest on | Its own entries | Its own entries, and from phase 2 on also those of public libraries. Never the other way round |

**An entry goes into the public library only if** a stranger can check it, and if its being there tells no stranger what somebody works on in private. Else it belongs in a library of one's own, even if the fact itself is public.

**A library of your own works today** with every command, as [ENTRIES.md](ENTRIES.md#a-library-of-your-own) shows; `cited` also needs an address on the web for it. But what a command prints goes to the vendor of the model that asked, and any agent with a shell can read the files themselves. So we recommend it for confidential knowledge only when these three things are there:

1. **Every way in knows who reads.** Whoever sets up a command or the MCP server for an agent names the vendor of its model. Beside a private library lies `agent-policy.toml`, the list of vendors that may receive it, in [the form that Agent Memory](https://github.com/Level5Factory/agent-memory/blob/main/docs/ADOPTION.md) and Agent Cognition read as well. A reader whose vendor isn't on it, or who isn't named, gets nothing from that library, not even its title, and still gets what the public ones have. Only a person or a model on the machine is local, and sees everything. An agent with a shell could still name another reader: this stops mistakes, and no agent that means to get round it.
2. **What may not leave the machine lies in a library of its own**, which says so in its `index.md`. No hosted model gets anything from it, whatever the list says. (Version 0.1 doesn't know this mark yet, so it refuses such a library as a whole.) The mark guards only what the tool prints, so the folder is outside every repository that is pushed and every folder that a hosted agent can read, and a person or a model on the machine writes and checks its entries. They may rest on entries of your other libraries, and never the other way round. `check` names each entry elsewhere that points into it.
3. **A check for secrets.** `check` looks for them, with a place for a program of the project's own that looks for names that may not appear, and a hook runs it before each commit. As a hosted agent may read what it prints, it names the file and the line, and never the secret, or the name in a library that stays on the machine. It can't undo that a hosted model has read or written the text.

If there is a library that the reader may not see, every answer says that there may be more, without a name or a number. Otherwise "nothing found" would be untrue. The log of questions (`--log`) is as confidential as the library, and lies outside its repository.

These four make it useful:

- `find` asks several libraries at once, and says from which one an entry comes.
- An entry can name a source that isn't a web page: a file at a commit, a command and what it printed, or what a person said on a day.
- An entry can rest on one in another library, by its address: a private one on a public one, and one that stays on the machine on any. It can also name the record in Memory that it began with, which no command prints.
- An entry can be about a thing, and not only a statement. That is what [the ontology](ONTOLOGY.md) is for.

## What they hand to each other

Nobody has to import anybody, and each part works without the others. They meet in files of the [Open Knowledge Format](https://github.com/open-knowledge-format/open-knowledge-format) 0.3, in addresses, and in commands with an exit code.

| From | To | What |
| --- | --- | --- |
| Knowledge | Context | `find --json`: the `entries` that fit, what was `left_out` for lack of room, or else the `nearest`. Each comes with how it is known, whether it holds and until when, why not, and a rough estimate of its tokens. The `entries` and the first of the `nearest` come with their text, and the others are only named. In both lists, what holds comes first, and then what fits best. Beside them stand the words of the question that none of the `entries` has, if there are any, and what could not be read. Context chooses and orders. It takes an entry whole or not at all, because the doubts and limits stand in its text |
| Knowledge | Cognition | The same command as a tool of an agent, and `cited` as a check. The same question gets the same letters until an entry changes or its day to look again comes, so a server can cache the prompt |
| Knowledge | Memory | An address for each entry. A decision names it as its source. An address with a commit in it keeps the wording for good |
| Memory | Knowledge | A hint that something may be worth knowing |

**From Memory to Knowledge.** What began as an experience can become an entry, but nothing is copied:

- **Into a library of your own:** somebody looks at the thing itself, writes the entry from what they see there, a second reader checks it, and the entry names the record in Memory that it began with (from phase 2 on).
- **Into the public library:** somebody looks the fact up anew in a public source and writes the entry from that. The entry says nothing of the record, because that is private. The memory may then name the entry as its source. If no public source shows the fact, it doesn't go there.

**When an entry falls**, `agent-knowledge cited FOLDER` names every place in a project that cites it, or cites something that rests on it.

### In Agent Cognition

Its engine needs no change. A project names both commands in `cognition.toml`:

```toml
[tools.knowledge]
description = "Finds checked facts about AI agents, models and their tools. Ask before you look one up on the web."
run = ["agent-knowledge", "find", "{question}"]
takes = { question = "The question, in a sentence." }
changes = "nothing"

[checks.cited]
run = ["agent-knowledge", "cited", "."]
```

We tried it with its version of 27 December 2026. If the library has nothing that fits, `find` ends with 1, which the engine shows to the agent as `failed`, together with the text that says so.

### What we ask of each

- **Memory:** take an `https` address of an entry as a source, as it does today with any address, and run `agent-knowledge cited` over its folder in its own reviews. Whether facts that stand in a library are left out of a memory, or cited, should be a setting there and not a rule, because Memory is to be used alone too. In our own projects we would switch it on.
- **Cognition:** nothing new. Its command `bench` compares agents on tasks with a known answer. We want to name the same agent twice in it, once with `find` in its instructions, to see whether knowledge helps. That needs tasks of ours that can't be done without a fact from outside.
- **Context:** make the last cut, and say what it needs from `find --json` that is not there. It starts no other tool: whoever runs the agent asks each one, for as much as the whole budget allows (`--budget`).

### What would be worth moving to a server or a sandbox

Of Agent Knowledge, nothing today. [A question takes about 0.1 seconds](QUALITY.md#5-what-does-it-take-to-run), a third of it to start Python, and 22 MB of memory, which is what Python alone takes. A server elsewhere would add a way over the network, a login and something to keep running, and it would save no token, because the answer is the same.

- **The heavy work is not in the tool.** Tests run on GitHub's machines already. Checking entries is the work of an agent that reads pages, and it can do that in any session, on any day, because all it needs and leaves behind is in Git.
- **What would change this:** a library of some thousand entries, where a question takes seconds because each one reads all files, or search by meaning, which needs a model. For the first, the MCP server would keep the library in memory before anything moves.
- **If the four get one common way to move work**, Agent Knowledge takes it. It needs no other one of its own: `find` is one call with text in and text out, and holds no state.

### Still open

- **Who builds a prompt within a budget.** Cognition does so today, and it is what Context is for. For Agent Knowledge it makes no difference who calls.
- **What an answer should fit.** The other three may say for which stage of the work, role, task or situation something is meant. A fact is the same for all of these, so `find` doesn't ask for them. If a log shows that this brings the wrong entries, it will.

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

Each phase has a gate. If it isn't passed, we say so, and don't go on with what it decides over. Each phase comes in pull requests of its own.

| Phase | What a project can do afterwards | Gate |
| --- | --- | --- |
| **1 A library that can be asked** (this version) | Ask by command, MCP or plain files; cite an entry; hear when it falls | Where the public library has the answer, agents are right at least as often as with a web search, for fewer tokens. It decides whether the public library grows. Until then we add only what this repository needs itself |
| **2 A library of your own** | Keep what is known in an organization and its projects, and ask it together with the public one. What a vendor may not see, or what may not leave the machine, the tool doesn't give away | No test gets anything out of a library that stays on the machine, or anything of a private one to a vendor that isn't on its list. On questions about an invented organization, agents are right at least as often as those that search its documents themselves, for fewer tokens. And people use it: within 60 days after the first project has begun, at least two projects have together asked 20 real questions, of either library, and a reader who sees question and answer finds at least a quarter of them answered. If the first fails, we recommend no library for confidential things. If one of the others fails, phase 3 doesn't begin |
| **3 Kinds and relations** | Ask for all things of a kind, for what needs what, and for who looks after it, as [the ontology](ONTOLOGY.md) defines them | [Its own](ONTOLOGY.md#the-gate), before it is built in full. If it fails, the owner decides over the relations and the commands |
| **4 Kept true** | Rely on it over months, with a count of what was wrong | Of 20 entries drawn by chance, at most one is wrong. Upkeep takes fewer tokens than the lookups save. It decides whether we go on recommending a library at all |
| **5 Only what the numbers ask for** | | |

**The first gate is still open.** In our first test the web search could open too few pages to be a fair rival, so [we repeat it](QUALITY.md). Phase 2 doesn't wait for that, because what is known inside an organization stands on no web page.

Phase 2 is all that [a tool and its libraries](#a-tool-and-its-libraries) says is missing, but for the things. The tool then also speaks of the library that it was given, by the title and the description in its `index.md`, and no longer of the outside world. A reader who may not see the library doesn't get these either.

Phase 5 holds what others have and we don't build before a number calls for it: search by meaning (once keyword search misses too many real questions), a watch on whether sources changed, anchors to the exact passage, and drafts written from a project's log of open questions.

Phase 2 shows whether anybody asks, and only phase 4 whether it pays.

**The stop rule:** if hardly anybody asks in phase 2, we build no more, and write no more public entries. The useful ones move to where they are used. The tool stays as it is for whoever keeps a library of their own, and the repository says so.

## What we assume, and what would show us wrong

| Assumption | It is wrong if |
| --- | --- |
| The projects look up the same facts often enough | In 60 days fewer than a quarter of real questions are answered. A first count found 13 of 230 outside addresses cited in two or more of our seven public repositories, and one of them in five, which is little |
| An organization asks about itself more often than about what everybody can read | In phase 2, no more questions are answered from the libraries of its own than from the public one |
| Kinds and relations help with some questions that a search by words can't answer | In phase 3, an agent does as well on them without |
| Questions written down with an entry help to find it | The search finds as much without them |
| 90, 180 and 365 days are good spans for facts that change fast, at a medium pace or slowly | Checks find more than one wrong entry in ten before its day, or none at all in many |
| A second reader that is a model finds most mistakes | A person who checks a sample finds more than one wrong in ten |
