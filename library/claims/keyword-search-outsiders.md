---
type: "Claim"
title: "Keyword search looks far better on questions that its own author wrote than on those of other people"
tags: ["retrieval", "tests"]
status: "stable"
generated: {"by": "process:first-reader", "at": "2026-12-27T14:08:00Z"}
verified: [{"by": "process:second-reader", "at": "2026-12-27T14:15:00Z"}]
stale_after: "2027-06-11"
sources: [{"resource": "https://arxiv.org/pdf/2608.06196v1", "title": "Comparative Approaches to Agent Retrieval over Large Skill Libraries", "x-agent-knowledge-where": "Section 5.2", "x-agent-knowledge-read": "2026-12-27"}]
x-agent-knowledge-kind: "read"
x-agent-knowledge-pace: "medium"
x-agent-knowledge-limits: "One organisation and one embedding model. The two sets of questions differ in size and in more than their author. It counts entries that were found, not tasks that were solved."
x-agent-knowledge-asked: ["How should I evaluate search over my own notes?", "Is BM25 enough without embeddings?"]
---

In a catalogue of 875 entries with one line each, keyword search (BM25) had the right entry among its first five for 95% of the author's 37 questions and for 50% of 117 from another team, which were worded so as not to echo the entries. Together with a small embedding model it was 95 and 74%.
