---
type: "Claim"
title: "A wiki that a model compiled from 24 papers cost far more than plain retrieval, both to build and to ask"
tags: ["knowledge", "retrieval", "cost"]
status: "stable"
generated: {"by": "process:first-reader", "at": "2026-12-27T14:16:00Z"}
verified: [{"by": "process:second-reader", "at": "2026-12-27T14:25:00Z"}]
stale_after: "2027-06-18"
sources: [{"resource": "https://arxiv.org/html/2605.18490v3", "title": "Single-Round Vector RAG vs an LLM-Compiled Wiki", "x-agent-knowledge-where": "Sections 5.1 and 6", "x-agent-knowledge-read": "2026-12-27"}]
x-agent-knowledge-kind: "read"
x-agent-knowledge-pace: "medium"
x-agent-knowledge-limits: "24 papers and 13 questions, only 4 of them about links between papers. One model did all the work, and two models of other makers judged it."
x-agent-knowledge-asked: ["Is the Karpathy LLM wiki pattern cheaper than RAG?", "Should an agent compile documents into a wiki first?"]
---

It took about 645 times the tokens to build, or about 100 times if tokens read from a cache count at their lower price, and about 21 times the tokens for each question, so it never paid back. It was better at linking papers than one round of retrieval, but retrieval that first splits the question closed most of that gap.
