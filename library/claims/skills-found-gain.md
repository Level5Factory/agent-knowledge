---
type: "Claim"
title: "Skills help agents less when they have to find them among 34,000, and hardly or not at all when no fitting one is there"
tags: ["skills", "retrieval"]
status: "stable"
generated: {"by": "process:first-reader", "at": "2026-12-27T14:26:00Z"}
verified: [{"by": "process:second-reader", "at": "2026-12-27T14:31:00Z"}]
stale_after: "2027-05-28"
sources: [{"resource": "https://arxiv.org/pdf/2604.04323v1", "title": "How Well Do Agentic Skills Work in the Wild", "x-agent-knowledge-where": "Figure 2a and the part on refinement", "x-agent-knowledge-read": "2026-12-27"}]
x-agent-knowledge-kind: "read"
x-agent-knowledge-pace: "medium"
x-agent-knowledge-limits: "The 34,000 skills are public ones, filtered only by licence, format and duplicates. The page gives no standard errors, so differences of one to three points may be chance. On a second benchmark, rewriting helped all three models by 4 to 6 points."
x-agent-knowledge-asked: ["Does a big shared skill library pay off?", "What happens when an agent must search for its own instructions?"]
---

One strong model solved 55.4% of the tasks when it was told to load the right skills, 40.1% when it had to find them, 38.4% when the fitting ones were not among them, and 35.4% with no skills. Two weaker models solved 33.5 and 26.7% when they had to find them, against 38.5 and 41.2% when told and 21.8 and 20.5% with none, and ended a little below none when the fitting ones were missing. Rewriting what was found helped the strong model, from 40.1 to 48.2%, when fitting skills were there, and not when they were missing. It made one weaker model worse.
