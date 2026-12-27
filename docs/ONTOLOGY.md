# The ontology: kinds of things, and relations between them

**State on 27 December 2026: a proposal, and nothing of it is built.** That there will be an ontology is given; which one is what this page proposes. It is [phase 3 of the plan](PLAN.md#the-order-of-work). This page says what it is for, what exists already, what we tried, and what we would build.

## What it is for

An entry today is a statement, and a search by words finds the statements that fit a question. That works for "what is the limit of the ledger?". We expect it to do badly on questions that need a complete list, or a way through several entries. (All examples on this page are invented.)

| Question | What it takes |
| --- | --- |
| What stops working if the ledger stops? | What needs it, read backwards, over several steps |
| Which services do we have? Is there one that sends faxes? | All things of one kind, and a word on whether that list is complete. Only then is "none" an answer |
| Who looks after it? Where does it run, and where is its code? | A relation from the ledger to a team, a place and a repository |
| What took the place of the old import? | A relation from the new thing to the old one |
| Is "the books" the same as the ledger? | One entry for the thing, with its other names |

These are questions about an organization and its projects. The library in this repository has hardly any of them, so the ontology is for [libraries of your own](PLAN.md#a-tool-and-its-libraries) first.

## What others measured

- **For a complete list, for what lacks something, and over several links,** typed records did [far better than the same records as plain text, searched by words](../library/claims/typed-records-lists.md): 0.90 against 0.34, where 1 is perfect. For what replaced what, their lead was much smaller, 0.97 against 0.79, and for ordinary questions their maker counts the two as equal. The maker also ran the test.
- **Who makes the ontology matters.** In a test on data files, one that was put in order by hand [helped by 8 to 13 points, and one that agents had built by themselves hardly at all](../library/claims/ontologies-built-by-agents.md). Weak ones did harm.
- **For simple facts, it is no better way to search.** Plain retrieval [did better than six of seven systems that search over a graph](../library/claims/graph-search-simple-facts.md). On questions that need several steps, five of the seven did better than it on novels, and three on medical texts.

What nobody seems to have measured, as far as our searches show: the same checked Markdown files with and without kinds and relations, read by an agent that can also search the files itself. That is [the gate](#the-gate) for building this.

## What exists

We read these on 27 December 2026. What a row says comes from the specification or the source code behind the link, unless it says otherwise.

| What | What it gives | What we take | Why not all of it |
| --- | --- | --- | --- |
| [Open Knowledge Format 0.3](https://github.com/open-knowledge-format/open-knowledge-format/blob/main/SPEC.md) | A free text for the kind (`type`), and links without a kind. It [puts off typed relations](../library/claims/okf-3-fields.md). Two drafts for a later version both have a list `relations` with a `type` and a `target` | `type` for the kind, and the form of that list under a name of our own | It defines only one kind, for approved calculations, and no general relations, only fields for one purpose each, such as the source or the replacement |
| [LOKF 0.12](https://github.com/nicholsn/lokf) | A profile of that format with 15 kinds, such as `Dataset`, `Metric` and `Policy`, and 17 relations, nearly all tied to a public vocabulary | Each of our words names its nearest public one, so that a library can be translated | In our trial, no kind fitted for four of ten things. It is mostly for data and documents |
| [Backstage](https://github.com/backstage/backstage/blob/master/docs/features/software-catalog/well-known-relations.md) | A catalogue of software: 9 kinds and 7 pairs of relations | Authors mostly write a relation in one direction, and the tool works out the other. Who owns a thing is somebody to ask, and that should decide no permission in running systems | Made for software. In our trial, no kind fitted for more than half of the things |
| [schema.org](https://schema.org), the W3C's [organization ontology](https://www.w3.org/TR/vocab-org/) and [PROV-O](https://www.w3.org/TR/prov-o/), [Dublin Core](https://www.dublincore.org/specifications/dublin-core/dcmi-terms/) | Public names for nearly everything; schema.org alone has over 900 kinds | Their names, as what ours are nearest to | Nobody picks the same one of 900 kinds twice (our guess) |
| [OWL 2](https://www.w3.org/TR/owl2-overview/), [RDF Schema](https://www.w3.org/TR/rdf12-schema/), [SHACL](https://www.w3.org/TR/shacl12-core/) | Languages to define kinds and relations | The idea that the ends of a relation are checked, as in SHACL | In RDF Schema, a relation at a wrong thing is by itself no mistake: it says that the thing is of the right kind. None of them has a word for "no circles", as far as we saw. Their tools are large |
| [LinkML 1.12](https://github.com/linkml/linkml) | The same in YAML, with translations into the others | A definition that can be translated into it | It took 178 MB with what it needs. It lets one state that a relation has no circles of one or two steps, but its check let them through when we tried |
| [Graphiti](https://github.com/getzep/graphiti), [Cognee](https://github.com/topoteretes/cognee), [GraphRAG](https://github.com/microsoft/graphrag) | Memories in which a model reads kinds and relations out of texts | - | No person checks what the model reads: it may invent names, and in Graphiti what doesn't fit is renamed, or dropped with a line in the log. They need a model, and a store for the graph or for vectors |
| Nothing: tags and links alone | What we have today | It stays the default. No entry has to have a relation | We expect it to answer the questions above badly. The gate tests that |

## What we tried

We had 80 short notes written about five invented organizations, from a software company to a food bank, by an agent that knew none of the vocabularies. Every thing in them was marked, 122 in all. Three models of different size, all of one vendor, then gave each thing a kind and named each relation that a note states. They could say that nothing fits.

| Vocabulary | Kinds, relations | Things without a fitting kind | Two readers chose the same kind | Relations without a fitting name |
| --- | --- | --- | --- | --- |
| **First 40 notes, 63 things** | | | | |
| Backstage | 9, 7 | 58% | 90% | 64% |
| Eight narrow kinds, made up for this | 8, 7 | 23% | 89% | 55% |
| Six wide kinds, our first draft | 6, 7 | 5% | 87% | 46% |
| **40 new notes, 59 things** | | | | |
| LOKF | 15, 15 | 43% | 91% | 49% |
| **Six wide kinds, our second draft** | 6, 6 | 1% | 95% | 23% |

- **A few wide kinds fit nearly everything.** Readers agreed on our first draft about as often as on the narrow ones, and on the second more often. Where two readers related the same two things, they also chose the same relation more often: 86% of the time, against 72 to 80% with the others. Each of the others leaves out things that most organizations have: Backstage words, papers, rooms and vans, the narrow ones people and papers, and LOKF machines and programs that are no service.
- **No vocabulary names all relations.** Even with ours, nearly a quarter of what the notes state between two things has no name: "is waiting for", "has paid for ten hours of", "applies to". More names would each be used once or twice. So **the text of an entry stays the statement**, and relations are an index beside it, for the few questions that need one.
- **What this doesn't show:** whether agents answer better with them. The notes were invented, the readers came from one vendor, and we wrote the second draft after we had seen the first result, though not the new notes. We gave LOKF and Backstage with short descriptions of ours, and left out two of LOKF's relations that only turn others round or say nothing. Both can be extended with kinds of one's own.

## What we would build

**A thing gets an entry of its own**, in `things/`. Its `type` says which kind of thing it is. (The field `x-agent-knowledge-kind` says something else: how a statement is known.) The text says what it is, and like every other entry it has a source, a second reader and a day to look again:

```markdown
---
type: "System"
title: "Ledger"
tags: ["billing"]
x-agent-knowledge-also: ["the books"]
x-agent-knowledge-relations: [{"type": "kept-by", "target": "/things/billing-team"}, {"type": "needs", "target": "/things/main-database"}]
---

Ledger books every payment. It needs the main database, and the billing team looks after it.
```

The fields that every entry has are left out here. Where the text names another thing, it also links to its entry, because other tools for the format read only such links.

**Six kinds:**

| Kind | What it is | Not | Nearest public name |
| --- | --- | --- | --- |
| `People` | Somebody who can be asked or who decides: a team, a role, a company, an authority, a person | The room or the system of a team | `schema:Organization`, `schema:Person` |
| `Project` | What people work on together towards a goal | A job that a machine does by itself: a `System` | `schema:Project` |
| `System` | What does something when it runs, is called or is used: a program, a service, a library, a model, a database, a machine, a vehicle | The repository with its code: a `Record` | `schema:SoftwareApplication`, for software |
| `Record` | What holds information or is handed over, and does nothing by itself: a repository, a document, a data set, a contract, a law, a file format | A database that is running: a `System` | `schema:CreativeWork` |
| `Place` | Where things are, run or meet: a building, a room, an environment, an account, a channel | The company that rents it out: `People` | `schema:Place`, for those that one can walk into |
| `Term` | A word with a meaning of its own here, which stands for many things | The name of one certain thing: that is an entry of its kind | `schema:DefinedTerm` |

**Seven relations.** Each is written at one end only, and the tool works out the other direction:

| Relation | From, to | What it says | Turned round | Nearest public name |
| --- | --- | --- | --- | --- |
| `about` | A statement, any thing | It says something about that thing | What is known about it | `schema:about` |
| `part-of` | Any, any | The smaller one belongs to the larger one. No circles | Its parts | `dcterms:isPartOf` |
| `needs` | Any, any | If the second stops, the first stops too, or can't be done | What stops with it | `dcterms:requires` |
| `kept-by` | Any, `People` | Who has to act if something is wrong with it. Others who can be asked stand in the text. It gives nobody a right to anything | What they look after | `schema:maintainer`, for software and data |
| `made-from` | Any, any | What it is made from, such as the repository with its code, or gets its data from. No circles | What is made from it | `prov:wasDerivedFrom` |
| `found-in` | Any, `Place`, `System` or `Record` | Where it is or runs | What is there | `schema:location`, for a `Place` |
| `replaces` | Any, any | The new one took the place of the old one. No circles | What replaced it | `dcterms:replaces` |

The public names are the nearest ones, and not the same. In schema.org, for example, a software application is also a creative work, and a project is also an organization. So a translation says "close to".

Two relations can hold at once: a service that runs on a machine is `found-in` it, and `needs` it as well. So whoever writes one of the others asks whether `needs` is true too. `show` adds a hint to what stops with a `System`: whatever is `made-from` it, and each `System` that is `found-in` it, "may stop too" if it has no `needs`.

The last six are those of our second draft. We have made `needs`, `kept-by` and `found-in` narrower since, because a fresh reader saw that they overlapped, and `about` is new. So the numbers above are not quite those of what stands here.

`rests-on`, `against` and `superseded_by` stay as they are. They are relations between statements, not between things: that a new service took the place of an old one doesn't mean that one entry took the place of another.

**There is no `related-to`.** A plain link says that already. Whoever finds no fitting relation writes a sentence.

**Kinds and relations of your own** stand in one file of the library, `ontology.toml`, which Python can read without another package. A kind says which of the six it is a sort of. A relation says from what to what it goes, what it is called turned round, and whether there may be circles:

```toml
[kinds.Service]
means = "A program that others call over the network"
is = "System"

[relations.paid-by]
means = "Whose budget it comes from"
from = ["System", "Project"]
to = ["People"]
turned-round = "pays for"
circles = false
```

So a tool or an agent that doesn't know `Service` still knows that it is a system, and a list of all systems has the services in it. A library can add words, but not change ours. A word that is taken out stays in the file with the one to use instead. Add one only when several entries need it and a question asks for it.

**That a list is complete is a statement too,** such as "These are all services in this library". It gets an entry with a source, a second reader and a day to look again, and `ontology.toml` names it beside the kind. The tool says that there is no other only while this holds in every library that was asked, and if there is none that the reader may not see. This is the one case in which entries are written before somebody needs them.

**The tool checks** that each kind and relation is known, that both ends are there and of a fitting kind, and that there is no circle where none may be. It says what is wrong and drops nothing. A thing holds under the same rule as every entry, and its relations hold only as long as it does.

**Two ways to ask:** `agent-knowledge things --type Service` lists all of a kind, those that don't hold with the reason, and says whether the list is complete. And `agent-knowledge show ledger` adds what is known about it and what stands at the other end of each relation, over several steps for `needs` and `part-of`. `find` stays as it is, but also finds a thing by its other names.

**What we would leave out:**

- **A model that reads kinds and relations out of texts by itself.** An agent may propose them in a draft. A second reader checks them like every other statement.
- **A copy of a catalogue that a system keeps itself**, such as a list of servers or a bill of materials. The entry says where that list is.
- **Reasoning.** Nothing is concluded but the other direction, the steps of `needs` and `part-of`, and the hint "may stop too".

## The gate

A simple trial version of both commands comes first, for this test only. We write an invented organization of about 60 things, and somebody who hasn't seen the relations writes the questions. Three ways are compared, each with all the facts in its texts, and in each the agent may search the files itself:

- **Statements only,** as today.
- **Things too,** with their other names, but no relations and no new command.
- **Things, relations and both commands.**

What has to come out:

1. **It helps where it should.** On 30 questions of the sorts in the first table, and with each model, the third way is right on at least 6 more than the first and on at least 3 more than the second, in the mean of three runs. If the first way already gets more than 24, the organization was too small, and we repeat it with a larger one.
2. **It harms nowhere else.** On 30 ordinary questions it is right on at most one less, and takes no more tokens.
3. **Readers agree.** Two readers who don't know of each other give the same kind to at least nine of ten things, and the same relation in at least eight of ten cases where both see one.

At least two models of different vendors take part, as agents and as readers, and whoever marks the answers doesn't see which way they came. The notes, questions and answers go into `bench/`, whatever comes out.

- **If the first fails,** we propose to drop the relations and the commands. Because relations are asked for, that is not ours to decide. Things stay if the second way is right on at least 3 more than the first, and otherwise only their kinds and other names, as fields of a statement.
- **If the second or the third fails,** we mend it and try once more with new notes and questions. If it fails again, we say so and ask what to do.

## Still open

- **People by name.** A person can be a thing, but then the library holds personal data. We would advise a role or a team instead, and let `check` point it out.
- **Which questions are really asked.** The five in the first table are our guess. The questions of phase 2 will show it, and a relation that nobody asks for goes.
- **The next version of the format.** If it settles on a form for typed relations, we take it. Ours is close to both drafts, so that will be a change of names.
