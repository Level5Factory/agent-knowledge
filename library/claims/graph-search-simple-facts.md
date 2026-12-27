---
type: "Claim"
title: "For simple facts, plain retrieval did better than six of seven systems that search over a graph, for fewer tokens where the paper counts them"
tags: ["retrieval", "cost"]
status: "stable"
generated: {"by": "process:first-reader", "at": "2026-12-27T16:45:00Z"}
verified: [{"by": "process:second-reader", "at": "2026-12-27T16:47:00Z"}]
stale_after: "2027-05-21"
sources: [{"resource": "https://arxiv.org/html/2506.05690v3", "title": "GraphRAG-Bench", "x-agent-knowledge-where": "Table 2, and the table of tokens for each question; the score is defined in the code of the benchmark", "x-agent-knowledge-read": "2026-12-27"}]
x-agent-knowledge-kind: "read"
x-agent-knowledge-pace: "medium"
x-agent-knowledge-limits: "One small model answered. The score weighs how many statements agree and how alike the texts are, so it is no share of right answers. On questions that need several steps, five of the seven did better than plain retrieval on the novels, and three on the medical texts."
x-agent-knowledge-asked: ["Is GraphRAG better than plain RAG?", "When is a knowledge graph worth it for retrieval?"]
---

On questions about single facts in novels, plain retrieval scored 58.8 of 100. Only one of seven graph systems did better, with 60.1, and plain retrieval that sorted once more what it had found did better than all of them, with 60.9. On medical texts, too, only one graph system beat plain retrieval, with 66.3 against 63.7. That one took about as many tokens for each question on the novels, 1,008 against 879. The others for which the paper gives a number took at least 3,400.
