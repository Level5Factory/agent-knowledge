---
type: "Claim"
title: "An outdated page of documentation led two of three models to call addresses that no longer exist"
tags: ["freshness", "knowledge"]
status: "stable"
generated: {"by": "process:first-reader", "at": "2026-12-27T14:08:00Z"}
verified: [{"by": "process:second-reader", "at": "2026-12-27T14:15:00Z"}]
stale_after: "2027-06-04"
sources: [{"resource": "https://developer.microsoft.com/blog/do-inconsistent-docs-hurt-ai-coding-agents/", "title": "Do inconsistent docs hurt AI coding agents?", "x-agent-knowledge-where": "The test with the CI/CD endpoints", "x-agent-knowledge-read": "2026-12-27"}]
x-agent-knowledge-kind: "read"
x-agent-knowledge-pace: "medium"
x-agent-knowledge-limits: "One product, whose maker ran the test, and three of 79 contradictions tried. No arm without documentation. The prompts linked the page, so it doesn't show whether agents would find it."
x-agent-knowledge-asked: ["What does stale documentation cost an AI agent?", "Do wrong docs break agents?"]
---

With the old page, Claude Sonnet 5.5 wrote dead API addresses in 10 of 15 runs and Claude Haiku 5.5 in 5 of 14. With the corrected page neither did so once. GPT-6.1 Terra looked at a second source in every run and was never misled. The runs ended with a working script, because a dead address shows itself, but the mending took Sonnet about 40% of a run's tokens (median).
