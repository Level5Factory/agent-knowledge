---
type: "Claim"
title: "Looking pages up with a small search script made answers from a wiki about a third cheaper, and slightly less correct and complete"
tags: ["retrieval", "cost"]
status: "draft"
generated: {"by": "process:first-reader", "at": "2026-12-27T14:31:00Z"}
stale_after: "2027-05-28"
sources: [{"resource": "https://arxiv.org/pdf/2607.04576", "title": "Progressive Disclosure for LLM-Maintained Wiki Knowledge Bases", "x-agent-knowledge-where": "Tables 1, 3 and 5", "x-agent-knowledge-read": "2026-12-27"}]
x-agent-knowledge-kind: "read"
x-agent-knowledge-pace: "medium"
x-agent-knowledge-limits: "One author, who was also the only human rater, one wiki and one model. The judge agreed poorly with that person. Where 58% was saved, equal quality was not shown. There was no arm without a wiki."
x-agent-knowledge-asked: ["Should an agent read the index or call a search command?", "How to cut token cost of a markdown knowledge base?"]
---

The wiki had 709 pages and an index file, which the agent could read but did not have to. The side with the script also had a one-line summary on each page and a slightly shorter index. A script that ranks pages by keywords and shows their summaries cost 30% less for each answer than an agent that could only open pages, 34% less than one that could also search the files with Glob and Grep, and 58% less where the index would have stood in every prompt. The whole score, which also counts citations and brevity, was level: 6.32 and 6.30 of 8. On correctness and completeness alone the script did worse by 0.18 points (95% interval 0.05 to 0.33).
