---
type: "Claim"
title: "With several documents, even the best model refused for the right reason in under half of the cases; with a single one, one model refused most questions that did have an answer"
tags: ["retrieval", "tests"]
status: "stable"
generated: {"by": "process:first-reader", "at": "2026-12-27T14:31:00Z"}
verified: [{"by": "process:second-reader", "at": "2026-12-27T14:32:00Z"}]
stale_after: "2027-06-04"
sources: [{"resource": "https://arxiv.org/html/2510.10390v1", "title": "RefusalBench: Generative Evaluation of Selective Refusal in Grounded Language Models", "x-agent-knowledge-where": "Abstract and Section 4.2", "x-agent-knowledge-read": "2026-12-27"}]
x-agent-knowledge-kind: "read"
x-agent-knowledge-pace: "medium"
x-agent-knowledge-limits: "Questions and documents that were changed on purpose so that the answer is missing, contradicts itself or doesn't fit the question. A refusal for a wrong reason counts as a miss here, so the 47% doesn't say how often the models made something up."
x-agent-knowledge-asked: ["Why should wrong answers and wrong refusals be counted apart?", "Do models know when the context is not enough?"]
---

Given several documents, even the best model refused for the right reason in only 47% of the cases where it should have. Given a single document, one model (GPT-4o) refused more than 60% of the questions that could be answered.
