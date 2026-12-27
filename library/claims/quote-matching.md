---
type: "Claim"
title: "To check a quote, compare it after evening out spaces, typographic signs and capitals, and not by likeness"
tags: ["citations", "tools"]
status: "stable"
generated: {"by": "process:first-reader", "at": "2026-12-27T14:16:00Z"}
verified: [{"by": "process:second-reader", "at": "2026-12-27T14:25:00Z"}]
stale_after: "2027-12-27"
sources: [{"resource": "https://arxiv.org/pdf/2612.09958v1", "title": "gTrex: Making LLM Extractions Auditable", "x-agent-knowledge-where": "The results on both corpora and Section V-D", "x-agent-knowledge-read": "2026-12-27"}]
x-agent-knowledge-kind: "read"
x-agent-knowledge-pace: "slow"
x-agent-knowledge-limits: "The authors tried their own tool and planted the changes themselves. It checks that a text is there, not that it supports a statement."
x-agent-knowledge-asked: ["Is fuzzy matching safe for verifying quotes?", "How do I check that a citation text is really in the source?"]
---

An exact comparison found 80% of 33,372 quotes that models had drawn from texts, and one that evens out spaces, typographic signs and capitals found 97%. On a larger set, 186,539 quotes from company filings, the two found only 37 and 76%. The evened-out one also refused all 1,403 planted changes of meaning. A comparison by likeness, with Python's difflib at 0.90, would have let 1,402 of them pass.
