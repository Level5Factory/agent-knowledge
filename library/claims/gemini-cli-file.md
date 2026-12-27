---
type: "Claim"
title: "Gemini CLI reads GEMINI.md, and takes other names such as AGENTS.md only from its settings"
tags: ["context-files", "tools"]
status: "stable"
generated: {"by": "process:first-reader", "at": "2026-12-27T14:16:00Z"}
verified: [{"by": "process:second-reader", "at": "2026-12-27T14:25:00Z"}]
stale_after: "2027-03-27"
sources: [{"resource": "https://geminicli.com/docs/cli/gemini-md", "title": "Provide context with GEMINI.md files, Gemini CLI", "x-agent-knowledge-where": "Customize the context file name", "x-agent-knowledge-read": "2026-12-27"}]
x-agent-knowledge-kind: "read"
x-agent-knowledge-pace: "fast"
x-agent-knowledge-limits: "The page was last updated on 18 June 2026. It also says that for users of the unpaid tier and of Google One, Antigravity CLI replaced this program on that day."
x-agent-knowledge-asked: ["How do I make Gemini use my AGENTS.md?"]
---

The setting is `context.fileName` in `settings.json`, and it can hold a list of names.
