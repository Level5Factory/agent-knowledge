---
type: "Claim"
title: "One sentence made coding agents go by the code when their instruction file was out of date"
tags: ["context-files", "freshness"]
status: "stable"
generated: {"by": "process:first-reader", "at": "2026-12-27T14:08:00Z"}
verified: [{"by": "process:second-reader", "at": "2026-12-27T14:15:00Z"}]
stale_after: "2027-06-11"
sources: [{"resource": "https://arxiv.org/pdf/2610.30571v1", "title": "Stale Instruction Files Override the Code in Coding Agents", "x-agent-knowledge-where": "Sections 4, 5.1, 5.2 and 5.3", "x-agent-knowledge-read": "2026-12-27"}]
x-agent-knowledge-kind: "read"
x-agent-knowledge-pace: "medium"
x-agent-knowledge-limits: "40 constructed Python projects and only conventions of code. In every one the file was wrong and the code was right, so it doesn't show what the sentence does when it is the other way round."
x-agent-knowledge-asked: ["What should an agent do when the docs and the code disagree?", "How to stop CLAUDE.md from overriding reality?"]
---

Two agents, Claude Code and Codex CLI, followed an outdated instruction file in 90.1% of 720 choices and the code in 4.2%. One of them named the conflict in 79 of 80 runs and still mostly obeyed the file. With a sentence that told them to follow the conventions of the existing code and to report each inconsistency, 91.4% of the choices went with the code.
