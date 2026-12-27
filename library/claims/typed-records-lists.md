---
type: "Claim"
title: "For complete lists and for finding what lacks something, typed records did far better than the same content as plain text, in a test by their maker"
tags: ["knowledge", "retrieval"]
status: "stable"
generated: {"by": "process:first-reader", "at": "2026-12-27T16:45:00Z"}
verified: [{"by": "process:second-reader", "at": "2026-12-27T16:47:00Z"}]
stale_after: "2027-05-28"
sources: [{"id": "report", "resource": "https://github.com/Trivyn/moosedev/blob/30f9e81a9e2e52cbe123ad91ca9a8d9a4f5c1d5d/bench/EVALUATION.md", "title": "MOOSEDev, State of the Evidence", "x-agent-knowledge-where": "Sections 2, 3 and 8", "x-agent-knowledge-read": "2026-12-27"}, {"id": "runs", "resource": "https://github.com/Trivyn/moosedev/blob/30f9e81a9e2e52cbe123ad91ca9a8d9a4f5c1d5d/bench/release/runs/runs_regraded.jsonl", "title": "The published answers of that test", "x-agent-knowledge-where": "Mean score of the arms B2 and B1-rag on the project codegraph, for each kind of question", "x-agent-knowledge-read": "2026-12-27"}]
x-agent-knowledge-kind: "read"
x-agent-knowledge-pace: "medium"
x-agent-knowledge-limits: "The maker of the records tested them, with one small model and few runs: four for each way on what lacks something, and four over several links. We found nobody who repeated it. An agent that searched the original documents itself reached 0.12 at most, but that isn't the same content."
x-agent-knowledge-asked: ["Does an ontology or a graph help an agent more than keyword search?", "What are typed relations good for in an agent's memory?"]
---

Agents answered questions about somebody else's software project. With typed records and a query language they reached 0.90 of 1 (F1), and with the same content as plain text and a keyword search (BM25) 0.34 [^report]. By kind of question [^runs]: 0.95 against 0.42 for listing everything of a kind, 0.75 against 0.14 for listing what lacks something, 0.83 against 0.25 over several links. For what replaced what, which isn't in the first two numbers, plain text came much closer, with 0.79 against 0.97.

For ordinary questions the maker calls the two equal, although on another collection the typed records had the right one among the first five more often (0.84 against 0.60) [^report]. The maker also says, without a number, that the lead goes when records are written down without types.
