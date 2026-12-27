# Agent Knowledge

What is known, for AI agents of any vendor: short statements, each with its source, its limits and the day to look again. A library of them about AI agents and their tools is here for everybody. You can keep one of your own beside it, about your organization and your projects.

Agents look the same things up again and again, and what they find is often half right: the page opens, but [it doesn't say what it is cited for](library/claims/cited-links-support.md). Here a statement counts only after a second reader, so far always another run of a language model, has compared it with its source. It stops counting when its day to look again has come.

**State:** version 0.1, the first one that can be asked. Its library is small and is about AI agents themselves: caching the start of a prompt, the Model Context Protocol (how programs offer tools to agents), files with instructions such as `AGENTS.md`, search, citations and outdated documents. In a first small test, on questions that the library covers, a stronger model got 20 of 23 right with it instead of 10 from memory, and a small one 10 instead of 2. Where the library had nothing, the small one often held back what it knew. Whether it pays for its upkeep is not known yet. [docs/QUALITY.md](docs/QUALITY.md) says what has been measured.

## When it helps

- You want a fact with its source, without a web search each time.
- Several projects repeat the same fact. You want to change it in one place, and each project to see for itself whether what it cites still holds.
- You need to know whether a statement was measured, read or only assumed.

It doesn't help with how your own code works, or with what you decided and tried. For those, see [who owns what](docs/PLAN.md#who-owns-what).

## Try it

It costs nothing and needs Python 3.11 or later. It needs no key, no account, no network once it is installed, and no other package. With [uv](https://docs.astral.sh/uv/):

```sh
uv tool install git+https://github.com/Level5Factory/agent-knowledge
agent-knowledge find "From how many tokens on does Claude cache a prompt?"
```

`pipx install` takes the same address. Without installing anything, read [the list of claims](library/claims/index.md).

The answer has up to three entries, as statements with their source are called here. `holds` means that a second reader has compared it with its source and that its day to look again has not come. The first one is:

```text
[/claims/claude-cache-minimum] Claude caches the start of a prompt only from 512 to 4,096 tokens on, depending on the model
(read; holds)
> It takes 512 tokens on the models of the Claude 5 and 5.5 families and later, except Sonnet 5, which takes 1,024 like Opus 4.8 and Sonnet 4.6. Opus 4.7 takes 2,048, and Opus 4.6, Opus 4.5 and Haiku 4.5 take 4,096. A shorter start is not cached and gives no error: `cache_creation_input_tokens` and `cache_read_input_tokens` are both 0 then. Writing for five minutes costs 1.25 times the normal price of input, and for an hour twice.
Doesn't show: Only what the page says for the API. Reading costs a tenth or less of the normal price, depending on the model; look it up there.
Source: https://platform.claude.com/docs/en/build-with-claude/prompt-caching (Cache limitations, and Pricing)
```

| `find` ends with | Meaning |
| --- | --- |
| 0 | Some entries share enough words with the question. See for yourself whether they answer it: `holds` only says that an entry was checked. In our test, about one in four questions that the library can't answer still ended this way |
| 1 | The library has no clear answer, and shows at most what is nearest. That says nothing about what is true |
| 2 | It could not look, or not everywhere |

## Give it to an agent

**With a shell:** two lines are enough, in the file with instructions that your agent reads. That is mostly `AGENTS.md`, but [not where Claude Code finds a `CLAUDE.md`](library/claims/claude-code-agents-md.md), and [not for Gemini CLI](library/claims/gemini-cli-file.md) unless you tell it so. Don't copy the entries there, because [text in every prompt costs more and doesn't clearly help](library/claims/context-files-solve-rate.md).

```markdown
Before you search the web for a fact about AI models, agents or their tools, run `agent-knowledge find "your question"`.
What you see for yourself beats what it says; if they differ, say so.
```

**In the cloud**, where each session starts in an empty container: put the line with `uv tool install` into the setup of that environment. It takes about three seconds and 0.6 MB, and has to reach GitHub. A question then takes [about 0.1 seconds](docs/QUALITY.md#5-what-does-it-take-to-run), and nothing runs in between.

**Over the Model Context Protocol:** most programs for agents take this in their settings. It offers one tool, `find`, which only reads.

```json
{"mcpServers": {"agent-knowledge": {"command": "agent-knowledge", "args": ["mcp"]}}}
```

**In a program:** `agent-knowledge find --json` gives the `entries` that fit, what was `left_out` for lack of room, and the `nearest` if nothing fits well enough. In `entries` and `nearest`, what holds comes first, and then what fits best. Each entry says whether it `holds` and until when, its `doubts`, and a [rough estimate](docs/QUALITY.md#5-what-does-it-take-to-run) of the `tokens` that its text takes. Where an entry is only named, its `text` is empty, and `agent-knowledge show` gives it. `not_covered` has the words of the question that none of the `entries` has, and says nothing if there are none. `problem` says what could not be read.

**With neither:** point it to `https://github.com/Level5Factory/agent-knowledge/blob/main/library/index.md`.

## Rely on an entry

Cite it by its address, such as `https://github.com/Level5Factory/agent-knowledge/blob/main/library/claims/mcp-stateless.md`. Then ask from time to time whether it still holds. The library comes with the tool, so update that first, or you ask an old copy:

```sh
uv tool upgrade agent-knowledge
agent-knowledge cited .            # names each entry that this folder cites and that doesn't hold any more
agent-knowledge show mcp-stateless # with the days, and what rests on it
```

`cited`, `due` and `check` end with 0 if there is nothing to do, with 1 if there is, and with 2 if they could not look.

## Questions

**Can I use it for a library of my own?** Yes, [this is how](docs/ENTRIES.md#a-library-of-your-own). But whatever a command prints goes to the vendor of the model that asks, and [nothing in the tool stops that yet](docs/PLAN.md#a-tool-and-its-libraries). So keep out what your vendor may not see.

**An entry is wrong, or I have a question or an idea.** [Open an issue](https://github.com/Level5Factory/agent-knowledge/issues/new/choose). For an entry, name it and say what you saw. Leave out anything private, and report a security problem [in private](https://github.com/Level5Factory/agent-knowledge/security/policy). To change something, open a pull request: [AGENTS.md](AGENTS.md) has the rules, for people as well.

**How is it meant to go on?** Next come libraries of your own that keep to what each vendor may see, and then [kinds of things and relations between them](docs/ONTOLOGY.md). See [docs/PLAN.md](docs/PLAN.md) for the plan and its gates, and [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) for the design.

**To remove it**, run `uv tool uninstall agent-knowledge` and take out the lines that you added.

## Licence

Licensed under either of the Apache License, Version 2.0 ([LICENSE-APACHE](LICENSE-APACHE)) or the MIT licence ([LICENSE-MIT](LICENSE-MIT)), at your option (SPDX: `MIT OR Apache-2.0`).

Unless you explicitly state otherwise, any contribution intentionally submitted for inclusion in the work by you, as defined in the Apache-2.0 licence, shall be dual licensed as above, without any additional terms or conditions.
