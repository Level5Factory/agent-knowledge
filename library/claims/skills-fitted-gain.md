---
type: "Claim"
title: "Skills that were chosen for a task raise the pass rate of agents by about 17 points"
tags: ["skills"]
status: "stable"
generated: {"by": "process:first-reader", "at": "2026-12-27T14:26:00Z"}
verified: [{"by": "process:second-reader", "at": "2026-12-27T14:31:00Z"}]
stale_after: "2027-05-28"
sources: [{"resource": "https://arxiv.org/abs/2602.12670v4", "title": "SkillsBench (version 4)", "x-agent-knowledge-where": "Abstract, Findings 1 and 6, Sections 5.1.1 and 5.1.3", "x-agent-knowledge-read": "2026-12-27"}]
x-agent-knowledge-kind: "read"
x-agent-knowledge-pace: "medium"
x-agent-knowledge-limits: "Each skill was picked for its task, so a shared collection that has to be searched will probably give less."
x-agent-knowledge-asked: ["How much do packaged instructions improve agent results?", "Do SKILL.md files work?"]
---

Over 87 tasks and 18 pairs of a model and its harness, skills that people had written independently of the benchmark and that were chosen for the task raised the average pass rate from 33.9 to 50.5%. The gain was between 4 and 26 points for each pair. Two or three skills helped as much as one, and four or more helped less. 13 of the 87 tasks got worse. In the three pairs where it was tried, skills that a model had written for itself ended below having none.
