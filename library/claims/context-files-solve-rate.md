---
type: "Claim"
title: "Instruction files in a repository don't clearly raise the solve rate of coding agents, and cost about a fifth more"
tags: ["context-files", "cost"]
status: "stable"
generated: {"by": "process:first-reader", "at": "2026-12-27T14:16:00Z"}
verified: [{"by": "process:second-reader", "at": "2026-12-27T14:25:00Z"}]
stale_after: "2027-06-18"
sources: [{"resource": "https://arxiv.org/abs/2602.11988v3", "title": "Evaluating AGENTS.md (version 3)", "x-agent-knowledge-where": "Section 4.2, Tables 2, 3 and 5", "x-agent-knowledge-read": "2026-12-27"}]
x-agent-knowledge-kind: "read"
x-agent-knowledge-pace: "medium"
x-agent-knowledge-limits: "Python repositories only, and only whether a task was solved. It tests knowledge about the repository itself, not about the outside world. The 19% is worked out from the paper's table; its text says at most 19%. The introduction of version 1 gave +4% and -3%, without tests of significance."
x-agent-knowledge-asked: ["Is an AGENTS.md or CLAUDE.md worth it?", "Do rules files make a coding assistant better or only more expensive?"]
---

Files written by a model moved the solve rate by -0.5 points on SWE-bench Lite and by -2 points on CTXbench. Files written by people, tried on CTXbench only, moved it by +2.4 points. None of the three differs significantly from having no file. The cost rose by 20 to 23% with files from a model and by about 19% on average with files from people. The one significant difference in quality is that files from people beat files from a model, by about 4 points.
