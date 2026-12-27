---
type: "Claim"
title: "Claude Code reads AGENTS.md by itself, but only where there is no CLAUDE.md"
tags: ["context-files", "tools"]
status: "stable"
generated: {"by": "process:first-reader", "at": "2026-12-27T14:08:00Z"}
verified: [{"by": "process:second-reader", "at": "2026-12-27T14:15:00Z"}]
stale_after: "2027-03-27"
sources: [{"resource": "https://code.claude.com/docs/en/memory", "title": "How Claude remembers your project, Claude Code Docs", "x-agent-knowledge-where": "AGENTS.md, and Choose which instruction files load", "x-agent-knowledge-read": "2026-12-27"}]
x-agent-knowledge-kind: "read"
x-agent-knowledge-pace: "fast"
x-agent-knowledge-limits: "Before version 2.1.281 some sessions still read CLAUDE.md only."
x-agent-knowledge-asked: ["Does Claude Code support AGENTS.md?", "Why is my AGENTS.md ignored by Claude?"]
---

It does so from version 2.1.277 on. If a CLAUDE.md or CLAUDE.local.md stands in the working folder or above it, only those are read, unless that file imports the other with `@AGENTS.md`. In `/config`, the setting for project instructions can make it read both.
