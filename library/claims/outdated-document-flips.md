---
type: "Claim"
title: "One outdated document in the prompt turned about a third of the right answers of two small models wrong"
tags: ["freshness", "retrieval"]
status: "stable"
generated: {"by": "process:first-reader", "at": "2026-12-27T14:16:00Z"}
verified: [{"by": "process:second-reader", "at": "2026-12-27T14:25:00Z"}]
stale_after: "2027-06-04"
sources: [{"resource": "https://arxiv.org/pdf/2609.31342v1", "title": "Stale-Document Poisoning", "x-agent-knowledge-where": "Appendix K, Table 12; Section 3.1 for GPT-5.5", "x-agent-knowledge-read": "2026-12-27"}]
x-agent-knowledge-kind: "read"
x-agent-knowledge-pace: "medium"
x-agent-knowledge-limits: "This table covers only these two small open models, with about 50 questions each. Elsewhere the same paper reports that an outdated document overturned 74 of 83 right medical answers of GPT-5.5, and fewer in small samples from other fields."
x-agent-knowledge-asked: ["How dangerous is old information in RAG?", "Can a stale source override what a model knows?"]
---

Of the questions that the models answered rightly without any document, an outdated one flipped 30% (Llama-3.1-8B, 53 questions) and 37% (Qwen2.5-7B, 51 questions). When the prompt also said to follow the document, it was 66 and 75%.
