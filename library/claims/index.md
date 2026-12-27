# In use

* [Questions about a fact that an agent's memory had stored wrongly or not at all were missed far more often than others](badly-written-facts.md) - memory, tests
* [Saying until when a statement holds worked for large models where showing dates hardly did](boundary-in-words.md) - freshness
* [Of the paths in instruction files that a program could not find, less than half were real mistakes](broken-paths-checker.md) - context-files, tests
* [A fixed start of 4,096 tokens or more is long enough for the prompt caches of Claude, OpenAI and Gemini on the models for which their pages give a length](cache-start-for-all.md) - prompt-caching, cost
* [Links in reports by leading research agents nearly always work, but often don't support what they are cited for](cited-links-support.md) - citations
* [Claude caches the start of a prompt only from 512 to 4,096 tokens on, depending on the model](claude-cache-minimum.md) - prompt-caching, cost
* [Claude Code reads AGENTS.md by itself, but only where there is no CLAUDE.md](claude-code-agents-md.md) - context-files, tools
* [Swapping only the days on which two versions of a page were collected changed the answers of five open models](collection-date-misleads.md) - freshness
* [A wiki that a model compiled from 24 papers cost far more than plain retrieval, both to build and to ask](compiled-wiki-cost.md) - knowledge, retrieval, cost
* [Instruction files in a repository don't clearly raise the solve rate of coding agents, and cost about a fifth more](context-files-solve-rate.md) - context-files, cost
* [Memories that follow from others stay right more often if the links between them are written down](derived-memories.md) - freshness, memory
* [Documentation helps a coding agent when it holds what the agent can't see for itself, and not reliably otherwise](docs-help-when-unseen.md) - context-files, knowledge
* [Two small models filled the gaps in the material they were given, and one instruction mostly stopped it](gaps-filled-silently.md) - retrieval, prompts
* [Gemini caches the start of a prompt by itself from 2,048 or 4,096 tokens on, depending on the model](gemini-cache-minimum.md) - prompt-caching, cost
* [Gemini CLI reads GEMINI.md, and takes other names such as AGENTS.md only from its settings](gemini-cli-file.md) - context-files, tools
* [For simple facts, plain retrieval did better than six of seven systems that search over a graph, for fewer tokens where the paper counts them](graph-search-simple-facts.md) - retrieval, cost
* [Between 3 and 13% of the addresses that ten models with web search cited had never existed, as far as can be told](invented-addresses.md) - citations
* [Keyword search answered about as well as an agent that searches the files itself, for a fortieth of the tokens](keyword-search-cheaper.md) - retrieval, cost
* [Keyword search looks far better on questions that its own author wrote than on those of other people](keyword-search-outsiders.md) - retrieval, tests
* [Many living reviews of medical research fall behind their own schedule, and none says that it has ended](living-reviews-lag.md) - freshness, process
* [Since its revision of 2026-07-28, the Model Context Protocol has no beginning handshake and no sessions](mcp-stateless.md) - mcp, formats
* [One sentence made coding agents go by the code when their instruction file was out of date](observed-code-rule.md) - context-files, freshness
* [OKF 0.3 has fields for sources, checks, freshness and replacement, but none for contradiction or for how a statement is known](okf-3-fields.md) - formats
* [The package okf-runtime reads and queries folders in OKF 0.3, over the command line and MCP, but describes no way to write them](okf-runtime-reads.md) - tools, formats
* [An ontology put in order by hand helped models to answer questions about data files, and one that agents built by themselves didn't](ontologies-built-by-agents.md) - knowledge, agents
* [From GPT-5.6 on, OpenAI caches the start of a prompt by itself from 1,024 tokens on](openai-cache-minimum.md) - prompt-caching, cost
* [OpenWiki ties statements to their evidence only in a wiki about a repository of code](openwiki-claims-code-only.md) - tools, knowledge
* [One outdated document in the prompt turned about a third of the right answers of two small models wrong](outdated-document-flips.md) - freshness, retrieval
* [An outdated page of documentation led two of three models to call addresses that no longer exist](outdated-page-misleads.md) - freshness, knowledge
* [About a fifth of the notes that were pinned to a passage on a live web page could no longer be placed](page-anchors-break.md) - citations, freshness
* [To check a quote, compare it after evening out spaces, typographic signs and capitals, and not by likeness](quote-matching.md) - citations, tools
* [A quote that is copied exactly often covers only a part of the statement that it is given for](quotes-partly-support.md) - citations
* [With several documents, even the best model refused for the right reason in under half of the cases; with a single one, one model refused most questions that did have an answer](refusal-with-documents.md) - retrieval, tests
* [Skills that were chosen for a task raise the pass rate of agents by about 17 points](skills-fitted-gain.md) - skills
* [Skills help agents less when they have to find them among 34,000, and hardly or not at all when no fitting one is there](skills-found-gain.md) - skills, retrieval
* [Some cheaper models judge citations about as well as the most expensive ones, but each has to be calibrated](small-models-check-citations.md) - citations, cost
* [For complete lists and for finding what lacks something, typed records did far better than the same content as plain text, in a test by their maker](typed-records-lists.md) - knowledge, retrieval

# Not confirmed yet

* [Looking pages up with a small search script made answers from a wiki about a third cheaper, and slightly less correct and complete](wiki-lookup-script.md) - retrieval, cost
