---
type: "Claim"
title: "Two small models filled the gaps in the material they were given, and one instruction mostly stopped it"
tags: ["retrieval", "prompts"]
status: "stable"
generated: {"by": "process:first-reader", "at": "2026-12-27T14:08:00Z"}
verified: [{"by": "process:second-reader", "at": "2026-12-27T14:15:00Z"}]
stale_after: "2027-06-18"
sources: [{"resource": "https://arxiv.org/pdf/2611.33428v1", "title": "When the Knowledge Runs Out", "x-agent-knowledge-where": "Table 2", "x-agent-knowledge-read": "2026-12-27"}]
x-agent-knowledge-kind: "read"
x-agent-knowledge-pace: "medium"
x-agent-knowledge-limits: "A pilot: 30 cases that one person wrote and labelled, and two small models, one of which was also the judge. With another judge it was 2 and 9%."
x-agent-knowledge-asked: ["How do I stop hallucination when context is incomplete?", "What to tell a model about missing information?"]
---

Where the material left out a part of the question, one model still made a statement on 71% of these parts and the other on 90%. Told to answer only from the material and to say so for each part that it doesn't cover, they did so on 0 and 6%. The second then also withheld 7% of what it could have answered.
