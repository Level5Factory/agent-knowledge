---
type: "Claim"
title: "Keyword search answered about as well as an agent that searches the files itself, for a fortieth of the tokens"
tags: ["retrieval", "cost"]
status: "stable"
generated: {"by": "process:first-reader", "at": "2026-12-27T14:08:00Z"}
verified: [{"by": "process:second-reader", "at": "2026-12-27T14:15:00Z"}]
stale_after: "2027-06-11"
sources: [{"resource": "https://arxiv.org/pdf/2607.26497v3", "title": "BM25 Wins at Scale", "x-agent-knowledge-where": "Abstract and the results by size", "x-agent-knowledge-read": "2026-12-27"}]
x-agent-knowledge-kind: "read"
x-agent-knowledge-pace: "medium"
x-agent-knowledge-limits: "Invented documents of one company, with questions that often use their exact words, which helps keyword search. One model read the results."
x-agent-knowledge-asked: ["grep or index for agents?", "How expensive is letting an agent explore files to answer?"]
---

Over 1,144 documents, the agent scored 77.4 and keyword search (BM25) 74.7, which may be chance. The agent took about 226,000 tokens for each question and keyword search 5,800. From about 10 million tokens of documents on, keyword search was ahead, and at 512,000 documents it led by 50.5 to 30.7.
