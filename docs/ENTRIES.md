# How to write an entry

## Should it be one?

Write an entry in the library of this repository only if all of these are true. For [one of your own](#a-library-of-your-own), the last three count.

1. **A stranger can check it** in a public source. What a project decided or tried belongs in its memory, and nothing private goes in here.
2. **It gives nothing away.** Would its being here tell a stranger what somebody works on in private? Then it belongs in a library of your own, even if the fact itself is public.
3. **An agent can't easily see it for itself** while it works, or tends to remember it wrongly. A number that is spread over several pages, a measured result, or something that changed after models were trained is a good entry. What one obvious page says in its first line is not.
4. **You had to look it up anyway.** Nothing is collected in advance.
5. **`agent-knowledge find` doesn't have it.** If it does and is wrong, mend that entry.

## Write it

One file in `library/claims/` holds one statement. Its name says what it is about, in small letters with `-` between the words, and never changes, because others cite it.

```markdown
---
type: "Claim"
title: "Herons sleep on one leg"
tags: ["birds"]
status: "draft"
generated: {"by": "process:first-reader", "at": "2030-01-01T10:00:00Z"}
stale_after: "2030-04-01"
sources: [{"resource": "https://example.com/atlas", "title": "Atlas of Birds", "x-agent-knowledge-where": "Table 4", "x-agent-knowledge-read": "2030-01-01"}]
x-agent-knowledge-kind: "read"
x-agent-knowledge-pace: "fast"
x-agent-knowledge-limits: "Grey herons only, in summer."
x-agent-knowledge-asked: ["How do wading birds rest?"]
---

Of 40 grey herons that were watched, 38 slept on one leg.
```

- **The title is the statement**, not its subject. Many readers see only that. It says no more than the text.
- **The text gives the numbers and for what they hold**, in your own words and in at most 1,200 characters. Copy no sentences from the source.
- **Links to other entries** go from the folder of the file, such as `../claims/a-name.md`, so that they work on the web too.
- **Each value stands in quotation marks or as JSON**, on one line. `agent-knowledge check` says what can't be read.

| Field | What it holds |
| --- | --- |
| `title` | The statement, in at most 200 characters |
| `tags` | At least one, for its field. Take one that is there if it fits |
| `type` | `Claim` for one statement, in `claims/`. `Review` for what several claims say together, in `reviews/` |
| `status` | `draft` until a second reader confirmed it, then `stable`. `deprecated` once it is replaced or withdrawn, with `superseded_by`, such as `/claims/a-name.md`, if there is a better one |
| `generated` | Who wrote it as it stands, here called `process:first-reader`, and when. Change the time with each change of what it says |
| `verified` | Who confirmed it, and when, as `[{"by": "process:second-reader", "at": "2030-01-02T10:00:00Z"}]`. It counts only if that was not before the last change, and by somebody else than the writer |
| `stale_after` | The day to look again |
| `sources` | An address with `https`, best one that names a version, the place in it (`x-agent-knowledge-where`), and the day on which it was read (`x-agent-knowledge-read`) |
| `x-agent-knowledge-kind` | `measured` by us, `read` in a source, `inferred`, `assumed` or `opinion` |
| `x-agent-knowledge-pace` | How soon it may change. `fast`: look again after 90 days at the latest, such as prices, limits and versions of products. `medium`: 180 days, such as results on current models. `slow`: 365 days |
| `x-agent-knowledge-limits` | What it doesn't show. `measured` and `read` need it |
| `x-agent-knowledge-rests-on` | The entries that it follows from, as `["/claims/a-name.md"]`. `inferred` needs it. If one of them falls, this one does too |
| `x-agent-knowledge-against` | The entries that speak against it |
| `x-agent-knowledge-wrong-if` | What would show that it is wrong. `assumed` needs it |
| `x-agent-knowledge-asked` | One to three questions that it answers, in words that it doesn't use itself |

An actor in `by` is `human:` with a name that is public anyway, or `process:` with what it did. Name no model there; the pull request says how it was made.

## Have it checked

A second reader, who is not the writer, opens the source and compares every number, name and statement. A page that opens is not enough: [cited pages often don't support the statement](../library/claims/cited-links-support.md). Only then does the entry get `verified` and become `stable`. If the source can't be opened, it stays a draft. Whoever changes a confirmed entry has it confirmed again: until then, `agent-knowledge check` names it.

Then run `agent-knowledge lists --library library` and `agent-knowledge check --library library` at the top of your checkout, and open a pull request. Without `--library`, an installed tool looks at the copy that came with it.

## Look again

`agent-knowledge due` names at most five entries whose day has come, or that rest on something withdrawn, first those on which most others rest. For each, do one of three things:

- **It still says so:** add a new time to `verified` and set a new `stale_after`.
- **It changed:** write what holds now, with a new time in `generated`, and have it checked. If somebody may still need the old statement, make a new entry instead and let the old one lead to it with `superseded_by`.
- **It is gone, or nobody asks for it:** set `deprecated`.

Then look at what rests on it, which `agent-knowledge show` names. Stop after five, or after an hour. What is left doesn't hold until somebody has looked at it, and neither does what rests on it. That is safe, but each project that cites it hears of it. So spread the days in `stale_after`, as we did, so that no more than five entries fall due in a week.

## A library of your own

Make a folder with an `index.md`, and in it the folders `claims` and `reviews`:

```markdown
---
okf_version: "0.3"
title: "What we know about herons"
x-agent-knowledge-home: "https://github.com/acme/facts/blob/main/library"
---

# Our facts
```

`x-agent-knowledge-home` is the address under which the folder can be read on the web. `cited` needs it to know what cites you, and the other commands do without it. A source needs an address with `https`, which may be one that only you can open. Give the folder to each command, after its name. After each change, write the lists anew and see what is wrong, and then ask:

```sh
agent-knowledge lists --library library
agent-knowledge check --library library
agent-knowledge find --library library "How do herons sleep?"
```

**Before anything confidential goes in:** what a command prints goes to the vendor of the model that asks, and the tool doesn't know yet which vendors may see what. [That comes next](PLAN.md#a-tool-and-its-libraries).
