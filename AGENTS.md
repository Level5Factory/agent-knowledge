# Rules for agents and contributors working here

What belongs here and what comes next is in [`docs/PLAN.md`](docs/PLAN.md), the design in [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md), the proposal for kinds and relations in [`docs/ONTOLOGY.md`](docs/ONTOLOGY.md), how to write an entry in [`docs/ENTRIES.md`](docs/ENTRIES.md), and what is measured in [`docs/QUALITY.md`](docs/QUALITY.md).

## The library

- **An entry has to earn its place.** A stranger can check it, an agent can't easily see it for itself, and somebody had to look it up anyway. Its being here tells nobody what somebody works on in private. Collect nothing in advance.
- **A second reader opens the source** and compares every number and statement before an entry becomes `stable`. The writer never confirms their own entry. What could not be opened stays a `draft`.
- **Say what it doesn't show.** Mark what is measured, read, inferred, assumed or an opinion as such.
- **An address never breaks.** An entry keeps its name for good. One that is replaced or withdrawn becomes `deprecated` and stays.
- **In your own words.** Copy no sentences from a source.
- **Few looks at a time.** `agent-knowledge due` names five at most. Stop after these.

## The code

- **These files are the current version.** Work that changes the plan or the design changes the file in the same pull request.
- **It installs nothing.** Only Python's standard library, from 3.11.
- **No vendor is built in.** Whatever one agent can do here, any other can do too: by command, over MCP, or by reading the files.
- **"Could not look" is never "nothing found".** Say which it was.
- **The texts at every way in stay the same** from call to call, because they stand at the start of a prompt.
- **Keep the layers.** A part imports only those above it in the architecture's table. The test reads the table.
- **Tests can fail.** Break one rule at a time, and count what was tried. Never skip or loosen a test to get a pass. If `tests/limits.toml` has to change for the worse, say beside it what that buys.
- **Copies stay copies.** `copies.toml` names the files that come from elsewhere. Change them there.

## Every change

- **Nothing confidential.** This repository is public. No name, content or detail of a private project appears in its files, commit messages, branch names, issues or pull requests. Examples and test data are invented.
- **Before anything goes out, three separate checks pass:** a guard with a private list of terms, your own reading, and a second reader who looks only for leaks. [This guide](https://github.com/Level5Factory/common-agent-infrastructure-operations/blob/main/docs/going-public.md) says how. If one fails or can't run, nothing goes out. Tell the owner in private about a leak that may be out already. The guard is for whoever also works on private projects. If you don't, there is no list to write, and the other two checks are enough.
- **Licences.** Permissive ones only, such as MIT, BSD, Apache-2.0 or ISC.
- **Before you say that work is done:** `mypy src tests bench`, `ruff check .`, `pytest` and `agent-knowledge check --library library` pass. They need `pip install -e . pytest mypy ruff`.
- **Review and merge.** Mark a pull request ready when it is finished. The owner merges it. Mend everything that a review names in one push.
