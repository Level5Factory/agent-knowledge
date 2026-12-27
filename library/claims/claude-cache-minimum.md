---
type: "Claim"
title: "Claude caches the start of a prompt only from 512 to 4,096 tokens on, depending on the model"
tags: ["prompt-caching", "cost"]
status: "stable"
generated: {"by": "process:first-reader", "at": "2026-12-27T14:08:00Z"}
verified: [{"by": "process:second-reader", "at": "2026-12-27T14:15:00Z"}]
stale_after: "2027-03-27"
sources: [{"resource": "https://platform.claude.com/docs/en/build-with-claude/prompt-caching", "title": "Prompt caching, Claude Docs", "x-agent-knowledge-where": "Cache limitations, and Pricing", "x-agent-knowledge-read": "2026-12-27"}]
x-agent-knowledge-kind: "read"
x-agent-knowledge-pace: "fast"
x-agent-knowledge-limits: "Only what the page says for the API. Reading costs a tenth or less of the normal price, depending on the model; look it up there."
x-agent-knowledge-asked: ["Why is my Anthropic prompt not being cached?", "How long must a system prompt be for cache_control to work?"]
---

It takes 512 tokens on the models of the Claude 5 and 5.5 families and later, except Sonnet 5, which takes 1,024 like Opus 4.8 and Sonnet 4.6. Opus 4.7 takes 2,048, and Opus 4.6, Opus 4.5 and Haiku 4.5 take 4,096. A shorter start is not cached and gives no error: `cache_creation_input_tokens` and `cache_read_input_tokens` are both 0 then. Writing for five minutes costs 1.25 times the normal price of input, and for an hour twice.
