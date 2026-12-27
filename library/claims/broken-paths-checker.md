---
type: "Claim"
title: "Of the paths in instruction files that a program could not find, less than half were real mistakes"
tags: ["context-files", "tests"]
status: "stable"
generated: {"by": "process:first-reader", "at": "2026-12-27T14:31:00Z"}
verified: [{"by": "process:second-reader", "at": "2026-12-27T14:32:00Z"}]
stale_after: "2027-06-25"
sources: [{"resource": "https://arxiv.org/pdf/2611.29916", "title": "Does the Agent's Map Match the Territory? Architectural Claims in AI Agent Context Files and Their Fit with the Code", "x-agent-knowledge-where": "Abstract and Sections 3.6, 3.10, 4.1 and 4.3", "x-agent-knowledge-read": "2026-12-27"}]
x-agent-knowledge-kind: "read"
x-agent-knowledge-pace: "medium"
x-agent-knowledge-limits: "One person judged the sample, after two models had proposed the answers. Public projects only."
x-agent-knowledge-asked: ["How accurate are linters for stale references in agent docs?", "Do rules files contain errors from the start?"]
---

In instruction files of 3,346 projects, one person looked at 180 of the paths that a checker had named as missing, and 42% were real mistakes (95% interval 35 to 50%). Of 184 rules in 115 projects on which parts of the code may import what, another part or an outside library, 33 were broken on the day on which they were written.
