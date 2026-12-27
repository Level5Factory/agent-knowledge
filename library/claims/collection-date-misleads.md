---
type: "Claim"
title: "Swapping only the days on which two versions of a page were collected changed the answers of five open models"
tags: ["freshness"]
status: "stable"
generated: {"by": "process:first-reader", "at": "2026-12-27T14:16:00Z"}
verified: [{"by": "process:second-reader", "at": "2026-12-27T14:25:00Z"}]
stale_after: "2027-06-25"
sources: [{"resource": "https://arxiv.org/pdf/2610.32191v1", "title": "Collection-Date Assignment Redirects Answers in Temporal QA", "x-agent-knowledge-where": "The main experiment, and Table 4 for the variants of the prompt", "x-agent-knowledge-read": "2026-12-27"}]
x-agent-knowledge-kind: "read"
x-agent-knowledge-pace: "medium"
x-agent-knowledge-limits: "The experimenters assigned most of the days. Days far from the one in the question changed little. A match with the benchmark's answer is what was measured."
x-agent-knowledge-asked: ["Does an 'accessed on' date confuse language models?", "Is retrieval time metadata harmful?"]
---

The two versions of each page, the times of their revisions and the questions stayed the same. Still, exact matches with the later answer fell by 38 to 51 points on 595 Wikipedia pages. Telling the models to ignore the day of collection didn't mend it. GPT-6 Astra showed no clear loss on the 128 pages on which it was tried.
