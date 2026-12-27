---
type: "Claim"
title: "Some cheaper models judge citations about as well as the most expensive ones, but each has to be calibrated"
tags: ["citations", "cost"]
status: "stable"
generated: {"by": "process:first-reader", "at": "2026-12-27T14:16:00Z"}
verified: [{"by": "process:second-reader", "at": "2026-12-27T14:25:00Z"}]
stale_after: "2027-05-28"
sources: [{"resource": "https://arxiv.org/pdf/2607.08700v1", "title": "Do You Need a Frontier Model as a Citation Verifier?", "x-agent-knowledge-where": "Table 2 and the results on factual support", "x-agent-knowledge-read": "2026-12-27"}]
x-agent-knowledge-kind: "read"
x-agent-knowledge-pace: "medium"
x-agent-knowledge-limits: "All 624 pairs came from one long report. The right answers came from a council of six models, the best one among them, and one person reviewed them. That best one agreed with them at kappa 0.64 on relevance. Not every small model did well."
x-agent-knowledge-asked: ["Which model should verify references cheaply?", "Can Haiku or mini models do fact checking?"]
---

Of eight models from three families, a small one was best at judging whether a source is relevant (F1 0.908). On whether a page supports a statement, their results could not be told apart. Models with a similar score still differed in how often they passed a wrong citation or failed a right one.
